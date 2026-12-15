"""Analytics belongs to canonical website pages, never the original evidence."""
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tests.test_site_not_found import _minimal_record
from arena.reporting import site
from arena.reporting.search import SearchIdentity


class Assets(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.scripts = []
        self.csp = ''
        self.feed(html)

    def handle_starttag(self, tag, attributes):
        values = dict(attributes)
        if tag == 'script' and values.get('data-measurement-id'):
            self.scripts.append(values)
        if tag == 'meta' and values.get('http-equiv') == 'Content-Security-Policy':
            self.csp = values['content']


class SiteAnalyticsTests(unittest.TestCase):
    def test_analytics_refreshes_translated_html_hashes(self):
        from arena.reporting.analytics import install_analytics

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            page = root / 'fr/index.html'
            page.parent.mkdir()
            page.write_text('<html><head><link rel="canonical" '
                            'href="https://safety.finaios.ai/fr/"></head><body>Bonjour</body></html>',
                            encoding='utf8')
            original = hashlib.sha256(page.read_bytes()).hexdigest()
            manifest = root / 'translation-manifest.json'
            manifest.write_text(json.dumps(dict(schemaVersion=1, published={'fr': ['']},
                                                files={'fr/index.html': original})), encoding='utf8')

            install_analytics(root, 'G-TEST123456')

            self.assertNotEqual(hashlib.sha256(page.read_bytes()).hexdigest(), original)
            result = json.loads(manifest.read_text('utf8'))
            self.assertEqual(result['files']['fr/index.html'],
                             hashlib.sha256(page.read_bytes()).hexdigest())
            self.assertEqual(result['published'], {'fr': ['']})

    def test_build_instruments_canonical_pages_and_preserves_evidence_and_hashes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            results = root / 'results'
            _minimal_record(results)
            record = next(results.rglob('record.json'))
            original = record.read_bytes()
            with patch.object(site, 'ANALYTICS_MEASUREMENT_ID', 'G-TEST123456', create=True):
                site.build_site(results, root / 'site')
            output = root / 'site'
            self.assertTrue((output / 'analytics.js').is_file(), 'Canonical pages need the analytics controller')
            actual_pages = 0
            for path in output.rglob('*.html'):
                html = path.read_text('utf8')
                canonical = SearchIdentity(html).canonical
                assets = Assets(html)
                if canonical and 'http-equiv="refresh"' not in html:
                    actual_pages += 1
                    self.assertEqual(len(assets.scripts), 1, path)
                    script = assets.scripts[0]
                    self.assertEqual(script['data-measurement-id'], 'G-TEST123456')
                    self.assertEqual(script['data-host'], 'safety.finaios.ai')
                    self.assertTrue((path.parent / script['src']).resolve().is_file(), path)
                    self.assertIn("script-src 'self' https://www.googletagmanager.com", assets.csp)
                    self.assertIn('https://www.google-analytics.com', assets.csp)
                    self.assertNotIn('unsafe-inline', assets.csp)
                    self.assertNotIn('unsafe-eval', assets.csp)
                else:
                    self.assertEqual(assets.scripts, [], path)
            self.assertGreater(actual_pages, 10)
            self.assertEqual(record.read_bytes(), original)
            manifest = json.loads((output / 'site-manifest.json').read_text('utf8'))
            for name, digest in manifest['files'].items():
                self.assertEqual(hashlib.sha256((output / name).read_bytes()).hexdigest(), digest, name)
            for path in output.rglob('export-manifest.json'):
                manifest = json.loads(path.read_text('utf8'))
                for name, digest in manifest['files'].items():
                    self.assertEqual(hashlib.sha256((path.parent / name).read_bytes()).hexdigest(), digest, name)


if __name__ == '__main__':
    unittest.main()
