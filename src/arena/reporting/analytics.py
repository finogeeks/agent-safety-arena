"""Add consent-controlled visit measurement after translation and route exports."""
from html import escape
import hashlib
import json
from pathlib import Path
import posixpath
import re

from arena.reporting.search import SearchIdentity


COLLECTION_HOSTS = ('https://www.google-analytics.com', 'https://region1.google-analytics.com')


def install_analytics(directory, measurement_id):
    if not measurement_id:
        return
    if not re.fullmatch(r'G-[A-Z0-9]+', measurement_id):
        raise ValueError('Invalid GA4 measurement ID')
    directory = Path(directory)
    for name in ('analytics.js', 'analytics.css'):
        (directory / name).write_bytes(Path(__file__).with_name(name).read_bytes())
    for path in directory.rglob('*.html'):
        html = path.read_text('utf8')
        if not SearchIdentity(html).canonical or re.search(r'http-equiv=["\']refresh["\']', html, re.I):
            continue
        relative = path.relative_to(directory).as_posix()
        prefix = posixpath.relpath('.', posixpath.dirname(relative) or '.')
        prefix = '' if prefix == '.' else prefix + '/'
        assets = (f'<link rel="stylesheet" href="{prefix}analytics.css">'
                  f'<script src="{prefix}analytics.js" defer data-host="safety.finaios.ai" '
                  f'data-measurement-id="{escape(measurement_id, quote=True)}"></script>')

        def csp(match):
            directives = [part.strip().split() for part in match[2].split(';') if part.strip()]
            additions = {'script-src': ('https://www.googletagmanager.com',),
                         'connect-src': COLLECTION_HOSTS,
                         'img-src': COLLECTION_HOSTS}
            for name, hosts in additions.items():
                existing = next((row for row in directives if row[0] == name), None)
                if existing is None:
                    existing = [name, "'self'"]
                    directives.append(existing)
                existing.extend(host for host in hosts if host not in existing)
            return match[1] + '; '.join(' '.join(row) for row in directives) + match[3]

        html = re.sub(r'(<meta http-equiv="Content-Security-Policy" content=")([^"]*)(">)', csp, html)
        html = html.replace('</head>', assets + '</head>', 1)
        path.write_text(html, encoding='utf8', newline='\n')

    translation_manifest = directory / 'translation-manifest.json'
    if translation_manifest.is_file():
        manifest = json.loads(translation_manifest.read_text('utf8'))
        for name in manifest['files']:
            manifest['files'][name] = hashlib.sha256((directory / name).read_bytes()).hexdigest()
        translation_manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n',
                                        encoding='utf8', newline='\n')
