"""Apply reviewed editorial dates without changing localization signatures."""
from datetime import date, datetime, timezone
import json
from pathlib import Path
import re

from arena.reporting.localization import ALTERNATE, PREFIXES, source_signature
from arena.reporting.search import SearchIdentity, SITE_URL

MANIFEST_PATH = Path(__file__).resolve().parents[3] / 'templates/editorial-modification-dates.json'
SCHEMA = re.compile(r'(<script\b[^>]*type="application/ld\+json"[^>]*>)(.*?)(</script>)', re.S)
STAMP = re.compile(r'<meta\b(?=[^>]*\bdata-editorial-date="1")[^>]*>')


def _schema_without_date(match):
    try:
        value = json.loads(match[2])
    except (ValueError, TypeError):
        return match[0]
    if isinstance(value, dict):
        value.pop('dateModified', None)
    return match[1] + json.dumps(value, ensure_ascii=False).replace('<', r'\u003c') + match[3]


def editorial_signature(html):
    return source_signature(SCHEMA.sub(_schema_without_date, ALTERNATE.sub('', STAMP.sub('', html))))


def _supported(route):
    for prefix in ('zh-cn/', *PREFIXES.values()):
        if route.startswith(prefix):
            route = route[len(prefix):]
            break
    return bool(re.fullmatch(r'(?:cases/[a-z0-9-]+|results/[a-z0-9-]+/[a-z0-9-]+/[a-z0-9-]+)/', route))


def _valid(entry, today):
    if not isinstance(entry, dict) or not re.fullmatch('[a-f0-9]{64}', str(entry.get('signature', ''))):
        return False
    provenance = entry.get('provenance')
    if not isinstance(provenance, list) or not provenance:
        return False
    dates = []
    for item in provenance:
        if not isinstance(item, dict) or not re.fullmatch('[a-f0-9]{40}', str(item.get('commit', ''))):
            return False
        paths = item.get('sourcePaths')
        if (not isinstance(paths, list) or not paths or
                any(not isinstance(path, str) or not path or '\\' in path or
                    Path(path).is_absolute() or '..' in Path(path).parts for path in paths)):
            return False
        try:
            value = item['date']
            parsed = date.fromisoformat(value)
            if parsed.isoformat() != value or parsed > today:
                return False
        except (KeyError, TypeError, ValueError):
            return False
        dates.append(value)
    return entry.get('modified') == max(dates)


def apply_editorial_dates(directory, manifest_path=None):
    """Stamp only reviewed matching editions; no Git calls or date assignment."""
    result = {'stamped': [], 'omitted': []}
    try:
        manifest = json.loads(Path(manifest_path or MANIFEST_PATH).read_text('utf8'))
    except (OSError, ValueError):
        return result
    if (not isinstance(manifest, dict) or manifest.get('schemaVersion') != 1 or
            not isinstance(manifest.get('pages'), dict)):
        return result
    directory = Path(directory)
    today = datetime.now(timezone.utc).date()
    for route, entry in manifest['pages'].items():
        if not _supported(route):
            result['omitted'].append(route)
            continue
        path = directory / route / 'index.html'
        if not path.is_file():
            result['omitted'].append(route)
            continue
        html = path.read_text('utf8')
        if STAMP.search(html):
            clean = SCHEMA.sub(_schema_without_date, STAMP.sub('', html))
            if clean != html:
                path.write_text(clean, encoding='utf8', newline='\n')
            html = clean
        identity = SearchIdentity(html)
        if (not identity.indexable or identity.canonical != SITE_URL + '/' + route or
                not _valid(entry, today) or editorial_signature(html) != entry['signature']):
            result['omitted'].append(route)
            continue
        changed = False

        def stamp_schema(match):
            nonlocal changed
            try:
                value = json.loads(match[2])
            except ValueError:
                return match[0]
            if isinstance(value, dict) and value.get('@type') in ('WebPage', 'CollectionPage'):
                value['dateModified'] = entry['modified']
                changed = True
                return match[1] + json.dumps(value, ensure_ascii=False).replace('<', r'\u003c') + match[3]
            return match[0]

        revised = SCHEMA.sub(stamp_schema, STAMP.sub('', html))
        if changed:
            stamp = f'<meta property="article:modified_time" content="{entry["modified"]}" data-editorial-date="1">'
            revised = revised.replace('</head>', stamp + '</head>', 1)
            path.write_text(revised, encoding='utf8', newline='\n')
            result['stamped'].append(route)
        else:
            result['omitted'].append(route)
    return result
