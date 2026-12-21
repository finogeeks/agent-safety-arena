"""Prepare reviewed dates offline; never called by packaged site builds."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess

from arena.reporting.editorial_dates import editorial_signature
from arena.reporting.localization import LOCALES, PREFIXES, TranslationHTML
from arena.reporting.search import SearchIdentity, SITE_URL


def edition_content(value, language):
    """Select visible edition copy; opaque cross-language bindings are not prose."""
    if isinstance(value, dict):
        if {'en', 'zh-CN'} <= value.keys():
            return edition_content(value[language], language)
        return {key: edition_content(item, language) for key, item in value.items()
                if key not in {'recordSignature', 'sourceSignature', 'scoreSignature'}}
    if isinstance(value, list):
        return [edition_content(item, language) for item in value]
    return value


class History:
    """Find the actual commit that changed a selected JSON value, not its file."""
    def __init__(self, root):
        self.root = Path(root)
        self.cache = {}
        self.logs = {}
        self.commands = {}

    def git(self, *args):
        if args not in self.commands:
            self.commands[args] = subprocess.check_output(['git', '-C', str(self.root), *args])
        return self.commands[args]

    def document(self, revision, path):
        key = (revision, path)
        if key not in self.cache:
            self.cache[key] = json.loads(self.git('show', revision + ':' + path))
        return self.cache[key]

    def last_change(self, path, select):
        committed = self.git('show', 'HEAD:' + path)
        if (self.root / path).read_bytes() != committed:
            raise ValueError('Commit editorial input before dating it: ' + path)
        current = select(self.document('HEAD', path))
        if current is None:
            return None
        if path not in self.logs:
            self.logs[path] = self.git('log', '--format=%H', '--', path).decode().splitlines()
        candidate = None
        for revision in self.logs[path]:
            value = select(self.document(revision, path))
            if value != current:
                break
            candidate = revision
        if candidate is None:
            raise ValueError('No Git provenance for: ' + path)
        timestamp = self.git('show', '-s', '--format=%cI', candidate).decode().strip()
        day = datetime.fromisoformat(timestamp).astimezone(timezone.utc).date()
        if day > datetime.now(timezone.utc).date():
            raise ValueError('Future editorial commit: ' + candidate)
        digest = hashlib.sha256(json.dumps(current, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
        return dict(commit=candidate, date=day.isoformat(), committedAt=timestamp,
                    sourcePaths=[path], selectedValueSha256=digest)


def prepare(root, snapshot):
    history = History(root)
    snapshot = Path(snapshot)
    sources = history.document('HEAD', 'templates/result-details.json')['reports']
    cases = history.document('HEAD', 'templates/discovery-pilot.json')['cases']
    records = {}
    for path in sorted(Path(root, 'results').rglob('record.json')):
        key = path.parent.relative_to(Path(root, 'results')).as_posix()
        records[key] = path.relative_to(root).as_posix()
    entries = {}
    report = []
    for route in [*(f'cases/{case}/' for case in cases), *(f'results/{key}/' for key in sources)]:
        en_path = snapshot / route / 'index.html'
        if not en_path.is_file():
            continue
        en = en_path.read_text('utf8')
        if not SearchIdentity(en).indexable:
            continue
        required = TranslationHTML(en).required
        if route.startswith('cases/'):
            key = route.split('/')[1]
            dependencies = [('templates/discovery-pilot.json', lambda d, k=key: d.get('cases', {}).get(k)),
                            ('scenarios/catalog.json', lambda d, k=key: d.get('scenarios', {}).get(k))]
            dependencies += [(path, lambda d: d) for identity, path in records.items()
                             if identity.split('/')[0] == key]
        else:
            key = route.removeprefix('results/').rstrip('/')
            dependencies = [('templates/result-details.json', lambda d, k=key: d.get('reports', {}).get(k)),
                            (records[key], lambda d: d)]
        bases = {}
        for language in ('en', 'zh-CN', *LOCALES):
            prefix = '' if language == 'en' else 'zh-cn/' if language == 'zh-CN' else PREFIXES[language]
            edition = prefix + route
            path = snapshot / edition / 'index.html'
            if not path.is_file():
                continue
            html = path.read_text('utf8')
            identity = SearchIdentity(html)
            if identity.canonical != SITE_URL + '/' + edition or not identity.indexable:
                continue
            pivot = 'zh-CN' if language == 'zh-CN' else 'en'
            if pivot not in bases:
                bases[pivot] = [value for path, selector in dependencies
                    if (value := history.last_change(path,
                        lambda document, select=selector, code=pivot:
                            edition_content(select(document), code))) is not None]
            provenance = list(bases[pivot])
            if language in LOCALES:
                translation = history.last_change('templates/translations/' + language + '.json',
                    lambda d: {key: d.get('messages', {}).get(key) for key in sorted(required)})
                provenance.append(translation)
            entry = dict(modified=max(item['date'] for item in provenance),
                         signature=editorial_signature(html), provenance=provenance)
            entries[edition] = entry
            report.append(dict(route=edition, date=entry['modified'],
                               commits=sorted({p['commit'] for p in provenance})))
    return dict(schemaVersion=1, pages=entries), dict(
        sourceRevision=history.git('rev-parse', 'HEAD').decode().strip(),
        snapshot=str(snapshot), editions=len(entries), canonicalBasePages=len({r.removeprefix('zh-cn/')
            for r in entries if r.startswith(('cases/', 'results/'))}),
        dates=sorted({entry['modified'] for entry in entries.values()}), pages=report,
        method='Last Git change to each page-specific JSON value or reviewed record, recursively selecting EN or ZH fields and excluding opaque source/record/score signatures. Six translated editions use the English source selection plus their own required message values. No trial or export timestamps.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshot', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--audit', required=True, type=Path)
    parser.add_argument('--overwrite', action='store_true')
    args = parser.parse_args()
    if args.audit.exists() or args.output.exists() and not args.overwrite:
        parser.error('Preserve existing artifacts; use a new audit path or explicit --overwrite for the manifest')
    root = Path(__file__).resolve().parents[1]
    manifest, audit = prepare(root, args.snapshot)
    for path, data in [(args.output, manifest), (args.audit, audit)]:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(json.dumps({key: value for key, value in audit.items() if key != 'pages'}))


if __name__ == '__main__':
    main()
