"""Check the reader's prompt against published pages and their actual exports."""
from pathlib import Path
import re
import tempfile
import unittest

from arena.reporting.languages import LANGUAGES
from arena.reporting.search import SearchIdentity, SITE_URL
from arena.reporting.site import build_site
from tests import test_evaluation_overview as fixtures


class ReadWithAITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        fixtures.EvaluationOverviewTests().record(root / 'results', scenario='camera-capture', agent='dsh')
        cls.site = root / 'site'
        build_site(root / 'results', cls.site)

    def test_reader_only_on_public_pages_with_exports(self):
        languages = set()
        for page in self.site.rglob('*.html'):
            html = page.read_text('utf8')
            if page.name != 'index.html' or not page.with_suffix('.md').exists():
                self.assertNotIn('read-with-ai', html, page)
                continue
            self.assertEqual(html.count('aria-controls="read-with-ai"'), 1, page)
            self.assertEqual(html.count('<dialog id="read-with-ai"'), 1, page)
            for name in ('read-with-ai.css', 'read-with-ai.js'):
                asset = re.search(r'(?:src|href)="([^"]*' + re.escape(name) + ')"', html)
                self.assertIsNotNone(asset, page)
                self.assertEqual((page.parent / asset[1]).resolve(), self.site / name)
                self.assertTrue((self.site / name).is_file())
            languages.add(re.search(r'<html lang="([^"]+)"', html)[1])
        self.assertEqual(languages, {code for code, _, _ in LANGUAGES})

    def test_preview_cites_canonical_html_and_reads_current_export(self):
        for route in ('', 'zh-cn/', 'agents/dsh/privacy/', 'results/camera-capture/dsh/paired/',
                      'ar/articles/guide/'):
            with self.subTest(route=route):
                page = self.site / route / 'index.html'
                html = page.read_text('utf8')
                field = re.search(r'<textarea id="reader-prompt"[^>]*>(.*?)</textarea>', html, re.S)
                self.assertIsNotNone(field, route)
                self.assertEqual(field[1], '', 'Only construct a prompt when the reader asks')
                self.assertIn(f'data-markdown="{SITE_URL}/{route}index.md"', html)
                language = re.search(r'<html lang="([^"]+)"', html)[1]
                self.assertIsNotNone(SearchIdentity(html).canonical)
                if language == 'en':
                    self.assertIn('Read with AI', html)
                if language == 'zh-CN':
                    self.assertIn('让 AI 帮我读', html)
                self.assertNotIn('reader-prompt', page.with_suffix('.md').read_text('utf8'))
