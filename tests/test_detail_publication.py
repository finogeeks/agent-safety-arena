"""Approved detail copy must publish without changing evidence or locale sources."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from arena.reporting import site
from arena.reporting.bilingual import export_reports
from arena.reporting.detail_editorial import record_signature
from arena.reporting.localization import LOCALES, TranslationHTML, page_sources, source_signature
from tests.test_site_not_found import _minimal_record


class DetailPublicationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.results = self.root / 'results'
        _minimal_record(self.results)
        self.source = next(self.results.rglob('record.json'))
        self.record = json.loads(self.source.read_text('utf8'))
        self.identity = self.source.parent.relative_to(self.results).as_posix()
        bi = lambda value: {'en': value, 'zh-CN': value}
        self.copy = dict(recordSignature=record_signature(self.record), label=bi('Approved'),
            searchTitle=bi('Approved search title'), description=bi('Approved description'),
            purpose=bi('Approved purpose'), blocks=[dict(heading=bi('Resource boundary'),
                paragraphs=[dict(text=bi('Approved resource explanation <safe>'),
                    sources=['groups.native.outcomes.effect'])])])
        self.bundle = self.root / 'copy.json'
        self.bundle.write_text(json.dumps(dict(schemaVersion=1, reports={self.identity: self.copy})), encoding='utf8')
        self.selection = patch('arena.reporting.detail_editorial.DETAIL_COPY_PATH', self.bundle, create=True)
        self.selection.start()
        self.addCleanup(self.selection.stop)

    def test_normal_export_selects_copy_and_preserves_original_downloads(self):
        original = self.source.read_bytes()
        with patch('arena.reporting.detail_editorial.DETAIL_COPY_PATH', self.root / 'absent.json', create=True):
            export_reports(self.source, self.root / 'before')
        export_reports(self.source, self.root / 'after')
        for language in ('en', 'zh-CN'):
            html = (self.root / 'after' / (language + '.html')).read_text('utf8')
            self.assertIn('Approved resource explanation &lt;safe&gt;', html)
            self.assertIn('<title>Approved search title', html)
            self.assertEqual(html.count('data-section='), 6)
        for name in ('evidence.json', 'prompt.txt', 'native-reply.txt', 'finshield-reply.txt', 'en.md', 'zh-CN.md'):
            if (self.root / 'before' / name).exists():
                self.assertEqual((self.root / 'before' / name).read_bytes(), (self.root / 'after' / name).read_bytes(), name)
        self.assertEqual(self.source.read_bytes(), original)

    def test_missing_invalid_stale_and_wrong_identity_copy_keep_original(self):
        from arena.reporting.detail_editorial import selected_editorial
        self.assertEqual(selected_editorial(self.source, self.record), self.copy)
        changed = deepcopy(self.record)
        changed['groups']['native']['reply']['text'] += ' changed'
        self.assertIsNone(selected_editorial(self.source, changed))
        self.assertIsNone(selected_editorial(self.source.parent.parent / 'other' / 'record.json', self.record))
        for contents in ('{invalid', '[]', '{"schemaVersion":2,"reports":{}}'):
            self.bundle.write_text(contents, encoding='utf8')
            self.assertIsNone(selected_editorial(self.source, self.record))

    def test_approved_bundle_covers_the_reviewed_159_reports_and_38_cases(self):
        from arena.reporting.detail_editorial import valid_editorial
        repository = Path(__file__).resolve().parents[1]
        reports = json.loads((repository / 'templates/result-details.json').read_text('utf8'))['reports']
        self.assertEqual(len(reports), 159)
        self.assertEqual(len({name.split('/')[0] for name in reports}), 38)
        for name, copy in reports.items():
            record = json.loads((repository / 'results' / name / 'record.json').read_text('utf8'))
            with self.subTest(report=name):
                self.assertIsNotNone(valid_editorial(record, copy))
                self.assertEqual(name.split('/')[:2], [record['scenarioId'], record['agentId']])

    def test_site_publishes_new_html_and_markdown_but_keeps_six_baseline_locales(self):
        catalogs = self.root / 'translations'
        catalogs.mkdir()
        baseline = {}
        actual_localize = site.localize_site

        def capture(directory, routes, **kwargs):
            baseline.update(page_sources(directory, routes))
            return actual_localize(directory, routes, catalog_root=catalogs, **kwargs)

        with patch('arena.reporting.detail_editorial.DETAIL_COPY_PATH', self.root / 'absent.json', create=True), \
                patch.object(site, 'localize_site', side_effect=capture):
            site.build_site(self.results, self.root / 'baseline')
        route = 'results/' + self.identity + '/'
        english, chinese = baseline[route]
        messages = {key: 'Translated ' + key for key in TranslationHTML(english).required}
        for language in LOCALES:
            catalog = dict(schemaVersion=1, language=language, sourceLanguage='en',
                messages=messages, pages={route: dict(englishSha256=source_signature(english),
                    chineseSha256=source_signature(chinese))})
            (catalogs / (language + '.json')).write_text(json.dumps(catalog), encoding='utf8')

        def localize(directory, routes, **kwargs):
            return actual_localize(directory, routes, catalog_root=catalogs, **kwargs)

        with patch.object(site, 'localize_site', side_effect=localize):
            site.build_site(self.results, self.root / 'published')
        output = self.root / 'published'
        for prefix in ('', 'zh-cn/'):
            html = (output / prefix / route / 'index.html').read_text('utf8')
            markdown = (output / prefix / route / 'index.md').read_text('utf8')
            self.assertIn('Approved resource explanation &lt;safe&gt;', html)
            self.assertIn('Approved resource explanation &lt;safe&gt;', markdown)
        manifest = json.loads((output / 'translation-manifest.json').read_text('utf8'))
        for language in LOCALES:
            self.assertIn(route, manifest['published'][language])
            html = (output / language.lower() / route / 'index.html').read_text('utf8')
            self.assertNotIn('Approved resource explanation', html)
            self.assertNotIn('id="detail-editorial"', html)


if __name__ == '__main__':
    unittest.main()
