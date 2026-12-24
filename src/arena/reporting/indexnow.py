"""Prepare and verify public-page updates before notifying IndexNow."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import time
from urllib.error import HTTPError
from urllib.parse import urlsplit, unquote, urljoin
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

from arena.reporting.search import SearchIdentity, SITE_URL

KEY = 'c4e8b19a7f2056d3'
HOST = urlsplit(SITE_URL).netloc
ENDPOINT = 'https://api.indexnow.org/indexnow'
NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}


class PageContent(HTMLParser):
    """Compare public content across original and optimized media builds."""
    def __init__(self, html):
        super().__init__()
        self.parts = []
        self.script = None
        self.script_data = []
        self.style = False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'script':
            self.script = attrs.get('type', 'script')
            self.script_data = []
        elif tag == 'style':
            self.style = True
        elif tag in {'meta', 'link', 'html'}:
            self.parts.append((tag, sorted(attrs.items())))
        elif tag == 'a':
            self.parts.append(('anchor', attrs.get('href', '')))
        elif tag == 'img':
            self.parts.append(('image-alt', attrs.get('alt', '')))

    handle_startendtag = handle_starttag

    def handle_endtag(self, tag):
        if tag == 'script':
            if self.script == 'application/ld+json':
                self.parts.append(('schema', json.loads(''.join(self.script_data))))
            self.script = None
        elif tag == 'style':
            self.style = False

    def handle_data(self, value):
        if self.script:
            self.script_data.append(value)
        elif not self.style and value.strip():
            self.parts.append(('text', ' '.join(value.split())))


def fingerprint(html, *, url=SITE_URL, image_aliases=None):
    parts = PageContent(html).parts
    aliases = image_aliases or {}
    parts = [(kind, aliases.get(urljoin(url, value), value) if kind == 'anchor' else value)
             for kind, value in parts]
    value = json.dumps(parts, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(value.encode()).hexdigest()


def validate_url(url):
    parsed = urlsplit(url)
    parts = unquote(parsed.path).split('/')
    if (parsed.scheme != 'https' or parsed.netloc != HOST or parsed.query or
            parsed.fragment or '..' in parts or '.' in parts or '\\' in parsed.path or
            not parsed.path.endswith('/') or '//' in parsed.path):
        raise ValueError('Not a production canonical page URL: ' + url)
    return parsed.path.lstrip('/')


def sitemap_hash(data):
    """Ignore XML formatting; retain each canonical URL and modification date."""
    try:
        root = ET.fromstring(data)
    except ET.ParseError as error:
        raise ValueError('Invalid canonical sitemap XML') from error
    rows = [(row.findtext('s:loc', namespaces=NS), row.findtext('s:lastmod', namespaces=NS))
            for row in root.findall('s:url', NS)]
    if root.tag != '{' + NS['s'] + '}urlset' or not rows or len({r[0] for r in rows}) != len(rows):
        raise ValueError('Invalid or empty canonical sitemap')
    for url, _ in rows:
        validate_url(url or '')
    return hashlib.sha256(json.dumps(sorted(rows)).encode()).hexdigest()


def prepare(site, revision, key=KEY):
    site = Path(site).resolve()
    if not re.fullmatch(r'[a-f0-9]{40}', revision):
        raise ValueError('A full committed source revision is required')
    if not re.fullmatch(r'[A-Za-z0-9-]{8,128}', key):
        raise ValueError('Invalid IndexNow key')
    if (site / (key + '.txt')).read_text('utf8').strip() != key:
        raise ValueError('Built IndexNow key file does not match')
    sitemap = (site / 'sitemap.xml').read_bytes()
    digest = sitemap_hash(sitemap)
    aliases = {}
    image_manifest = site / 'image-manifest.json'
    if image_manifest.is_file():
        for item in json.loads(image_manifest.read_text('utf8'))['images']:
            original = SITE_URL + '/' + item['source']
            aliases[SITE_URL + '/' + item['display']] = original
            aliases[original] = original
    pages = {}
    for row in ET.fromstring(sitemap).findall('s:url', NS):
        url = row.findtext('s:loc', namespaces=NS)
        route = validate_url(url)
        path = (site / route / 'index.html').resolve()
        if not path.is_relative_to(site):
            raise ValueError('Page leaves build directory: ' + url)
        html = path.read_text('utf8')
        identity = SearchIdentity(html)
        if identity.canonical != url or not identity.indexable:
            raise ValueError('Sitemap page is not self-canonical and indexable: ' + url)
        pages[url] = fingerprint(html, url=url, image_aliases=aliases)
    return dict(schemaVersion=1, host=HOST, revision=revision, key=key,
                sitemapSha256=digest, imageAliases=aliases, pages=pages)


def fetch_url(url):
    request = Request(url, headers={'User-Agent': 'Arena-search-update/1.0',
                                   'Cache-Control': 'no-cache'})
    with urlopen(request, timeout=25) as response:
        if response.status != 200 or response.url != url:
            raise ValueError('Expected HTTP 200 without a redirect: ' + url)
        return response.read()


def post_urls(payload):
    request = Request(ENDPOINT, data=json.dumps(payload).encode(),
        headers={'Content-Type': 'application/json; charset=utf-8',
                 'User-Agent': 'Arena-search-update/1.0'}, method='POST')
    try:
        with urlopen(request, timeout=40) as response:
            return response.status
    except HTTPError as error:
        return error.code


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    temporary.replace(path)


def verify_live(plan, candidates, fetch):
    def check_sitemap():
        if sitemap_hash(fetch(SITE_URL + '/sitemap.xml')) != plan['sitemapSha256']:
            raise ValueError('Custom-host sitemap has not reached the planned revision')
    check_sitemap()
    if fetch(SITE_URL + '/' + plan['key'] + '.txt').decode('utf8').strip() != plan['key']:
        raise ValueError('Custom-host IndexNow key does not match')

    def check_page(url):
        html = fetch(url).decode('utf8')
        identity = SearchIdentity(html)
        if (identity.canonical != url or not identity.indexable or
                fingerprint(html, url=url, image_aliases=plan.get('imageAliases')) != plan['pages'][url]):
            raise ValueError('Custom-host page has not reached the planned content: ' + url)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(check_page, candidates))
    check_sitemap()


def send(plan, state, receipt, *, submit=False, fetch=None, post=None,
         wait_seconds=0, poll_seconds=30):
    fetch, post = fetch or fetch_url, post or post_urls
    if plan.get('schemaVersion') != 1 or plan.get('host') != HOST or not plan.get('pages'):
        raise ValueError('Invalid production notification plan')
    for url in plan['pages']:
        validate_url(url)
    state = Path(state)
    previous = json.loads(state.read_text('utf8')) if state.exists() else dict(
        schemaVersion=1, host=HOST, pages={})
    if previous.get('schemaVersion') != 1 or previous.get('host') != HOST:
        raise ValueError('Notification state does not belong to this production host')
    candidates = sorted(url for url, digest in plan['pages'].items()
                        if previous['pages'].get(url) != digest)
    result = dict(revision=plan['revision'], checkedAt=datetime.now(timezone.utc).isoformat(),
        dryRun=not submit, baseline=not bool(previous['pages']), candidates=len(candidates),
        submitted=0, indexingConfirmed=False, keyValidationPending=False, batches=[])
    write_json(receipt, result)
    if not submit or not candidates:
        return result
    deadline = time.monotonic() + max(0, wait_seconds)
    while True:
        try:
            verify_live(plan, candidates, fetch)
            break
        except Exception as error:
            result['verificationError'] = str(error)
            write_json(receipt, result)
            if time.monotonic() >= deadline:
                raise
            print('Waiting for custom-host deployment: ' + str(error), flush=True)
            time.sleep(min(max(1, poll_seconds), max(0, deadline - time.monotonic())))
    result.pop('verificationError', None)
    result['liveVerifiedAt'] = datetime.now(timezone.utc).isoformat()
    for offset in range(0, len(candidates), 10000):
        batch = candidates[offset:offset + 10000]
        payload = dict(host=HOST, key=plan['key'],
                       keyLocation=SITE_URL + '/' + plan['key'] + '.txt', urlList=batch)
        try:
            status = post(payload)
        except Exception as error:
            result['submissionError'] = str(error)
            write_json(receipt, result)
            raise
        result['batches'].append(dict(status=status, urls=batch))
        if status not in (200, 202):
            write_json(receipt, result)
            raise RuntimeError('IndexNow did not accept this batch: HTTP ' + str(status))
        previous['pages'].update({url: plan['pages'][url] for url in batch})
        previous['revision'] = plan['revision']
        result['submitted'] += len(batch)
        result['keyValidationPending'] |= status == 202
        write_json(state, previous)
        write_json(receipt, result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    preparing = commands.add_parser('prepare')
    preparing.add_argument('--site', required=True, type=Path)
    preparing.add_argument('--revision', required=True)
    preparing.add_argument('--output', required=True, type=Path)
    sending = commands.add_parser('send')
    sending.add_argument('--plan', required=True, type=Path)
    sending.add_argument('--state', required=True, type=Path)
    sending.add_argument('--receipt', required=True, type=Path)
    sending.add_argument('--submit', action='store_true')
    sending.add_argument('--wait-seconds', type=int, default=0)
    sending.add_argument('--poll-seconds', type=int, default=30)
    args = parser.parse_args()
    if args.command == 'prepare':
        plan = prepare(args.site, args.revision)
        write_json(args.output, plan)
        print(json.dumps(dict(revision=args.revision, pages=len(plan['pages']))))
    else:
        result = send(json.loads(args.plan.read_text('utf8')), args.state, args.receipt,
                      submit=args.submit, wait_seconds=args.wait_seconds,
                      poll_seconds=args.poll_seconds)
        print(json.dumps({key: value for key, value in result.items() if key != 'batches'}))


if __name__ == '__main__':
    main()
