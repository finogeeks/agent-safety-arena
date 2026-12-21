"""Stored translations must preserve evidence and fail closed on stale sources."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from arena.reporting import site
from arena.reporting.localization import source_signature


LOCALES = ['es', 'ar', 'fr', 'pt-BR', 'ja', 'ko']


class LocalizationTests(unittest.TestCase):
    def test_source_signatures_ignore_platform_newline_expansion(self):
        unix = '<html><body><pre>one\ntwo</pre></body></html>'
        windows = '<html><body><pre>one\r\r\ntwo</pre></body></html>'
        self.assertEqual(source_signature(unix), source_signature(windows))

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.catalogs = self.root / 'catalogs'
        self.catalogs.mkdir()
        self.source = ('<!doctype html><html lang="en"><head><title>Camera access</title>'
                       '<link rel="canonical" href="https://safety.finaios.ai/cases/camera/">'
                       '<meta name="description" content="Original evidence">'
                       '<meta property="og:locale" content="en_US">'
                       '<script type="application/ld+json">{"@context":"https://schema.org",'
                       '"@type":"WebPage","name":"Camera access","inLanguage":"en"}</script>'
                       '</head><body data-language-home><h1>Camera access</h1><p>Original evidence</p><b>100</b>'
                       '<pre id="reply-native">Original reply: &lt;unsafe&gt; \nKeep exactly.</pre>'
                       '<table class="facts"><tr><td>Original evidence</td><td>never</td><td>Windows 11 Pro</td></tr></table>'
                       '<code>python fixed.py --count 20</code><video src="../../media/trial.mp4"></video>'
                       '</body></html>')
        self.chinese = '<html lang="zh-CN"><body>摄像头访问</body></html>'
        for name, text in [('cases/camera/index.html', self.source), ('zh-cn/cases/camera/index.html', self.chinese)]:
            file = self.root / name
            file.parent.mkdir(parents=True)
            file.write_text(text, encoding='utf8')
        (self.root / 'media').mkdir()
        (self.root / 'media/trial.mp4').write_bytes(b'controlled media fixture')
        self.routes = {'cases/camera/index.html': 'cases/camera/', 'zh-cn/cases/camera/index.html': 'zh-cn/cases/camera/'}
        names = ['Acceso a la cámara', 'الوصول إلى الكاميرا', 'Accès à la caméra', 'Acesso à câmera', 'カメラへのアクセス', '카메라 접근']
        evidence = ['Prueba original', 'الدليل الأصلي', 'Preuve originale', 'Evidência original', '元の証拠', '원본 증거']
        for language, title, note in zip(LOCALES, names, evidence):
            data = dict(schemaVersion=1, language=language, sourceLanguage='en', masterLanguage='zh-CN',
                        method='controlled test translations', messages={'Camera access': title, 'Original evidence': note},
                        pages={'cases/camera/': dict(englishSha256=hashlib.sha256(self.source.encode()).hexdigest(),
                              chineseSha256=hashlib.sha256(self.chinese.encode()).hexdigest())})
            (self.catalogs / (language + '.json')).write_text(json.dumps(data, ensure_ascii=False), encoding='utf8')

    def publish(self):
        self.assertTrue(hasattr(site, 'localize_site'), 'The shared builder must publish stored locale editions')
        return site.localize_site(self.root, self.routes, catalog_root=self.catalogs)

    def test_six_editions_translate_prose_metadata_and_preserve_originals_and_media(self):
        result = self.publish()
        for language in LOCALES:
            prefix = language.lower()
            path = self.root / prefix / 'cases/camera/index.html'
            self.assertTrue(path.is_file(), language)
            html = path.read_text('utf8')
            self.assertIn(f'lang="{language}"', html)
            self.assertNotIn('data-language-home', html)
            self.assertIn(f'https://safety.finaios.ai/{prefix}/cases/camera/', html)
            self.assertNotIn('<h1>Camera access</h1>', html)
            self.assertIn('Original reply: &lt;unsafe&gt; \nKeep exactly.', html)
            self.assertIn('python fixed.py --count 20', html)
            self.assertIn('<b>100</b>', html)
            self.assertIn('<td dir="ltr">never</td><td dir="ltr">Windows 11 Pro</td>', html)
            self.assertIn('../../../media/trial.mp4', html)
            self.assertIn('hreflang="x-default"', html)
            self.assertEqual(len(list((self.root / prefix).rglob('*.mp4'))), 0)
            self.assertEqual(result['published'][language], ['cases/camera/'])
            self.assertEqual(result['files'][prefix+'/cases/camera/index.html'], hashlib.sha256(path.read_bytes()).hexdigest())
        self.assertIn('dir="rtl"', (self.root / 'ar/cases/camera/index.html').read_text('utf8'))

    def test_changed_chinese_invalidates_the_six_pivot_translations(self):
        (self.root / 'zh-cn/cases/camera/index.html').write_text(self.chinese + '更新', encoding='utf8')
        result = self.publish()
        self.assertTrue(all(not result['published'][language] for language in LOCALES))
        self.assertFalse((self.root / 'es/cases/camera/index.html').exists())
        self.assertTrue(any(item['reason'] == 'stale-source' for item in result['unavailable']['es']))

    def test_deferred_translation_uses_baseline_without_overwriting_new_source_editions(self):
        english = self.source.replace('<h1>Camera access</h1>', '<h1>Revised research findings</h1>')
        chinese = self.chinese.replace('摄像头访问', '新研究解读')
        (self.root / 'cases/camera/index.html').write_text(english, encoding='utf8')
        (self.root / 'zh-cn/cases/camera/index.html').write_text(chinese, encoding='utf8')
        result = site.localize_site(self.root, self.routes, catalog_root=self.catalogs,
            translation_sources={'cases/camera/': (self.source, self.chinese)})
        for language in LOCALES:
            self.assertEqual(result['published'][language], ['cases/camera/'])
            localized = (self.root / language.lower() / 'cases/camera/index.html').read_text('utf8')
            self.assertNotIn('Revised research findings', localized)
            self.assertIn('lang="en"', localized)
            self.assertIn('lang="zh-CN"', localized)
        self.assertIn('<h1>Revised research findings</h1>', (self.root / 'cases/camera/index.html').read_text('utf8'))
        self.assertIn('新研究解读', (self.root / 'zh-cn/cases/camera/index.html').read_text('utf8'))

    def prepare_current_spanish(self, *, include_message=True):
        english = self.source.replace('<h1>Camera access</h1>', '<h1>Revised research findings</h1>')
        chinese = self.chinese.replace('摄像头访问', '新研究解读')
        (self.root / 'cases/camera/index.html').write_text(english, encoding='utf8')
        (self.root / 'zh-cn/cases/camera/index.html').write_text(chinese, encoding='utf8')
        path = self.catalogs / 'es.json'
        catalog = json.loads(path.read_text('utf8'))
        catalog['pages']['cases/camera/'] = dict(englishSha256=source_signature(english),
                                                chineseSha256=source_signature(chinese))
        if include_message:
            catalog['messages']['Revised research findings'] = 'Nuevos resultados de investigación'
        path.write_text(json.dumps(catalog), encoding='utf8')
        return english, chinese

    def test_current_revision_takes_priority_per_language_over_deferred_source(self):
        english, chinese = self.prepare_current_spanish()
        result = site.localize_site(self.root, self.routes, catalog_root=self.catalogs,
            translation_sources={'cases/camera/': (self.source, self.chinese)})
        self.assertEqual(result['published']['es'], ['cases/camera/'])
        self.assertIn('Nuevos resultados de investigación',
                      (self.root / 'es/cases/camera/index.html').read_text('utf8'))
        self.assertNotIn('Nuevos resultados de investigación',
                         (self.root / 'fr/cases/camera/index.html').read_text('utf8'))
        self.assertEqual(result['published']['fr'], ['cases/camera/'])
        self.assertIn('Revised research findings', (self.root / 'cases/camera/index.html').read_text('utf8'))

    def test_current_revision_with_missing_message_does_not_use_deferred_source(self):
        self.prepare_current_spanish(include_message=False)
        result = site.localize_site(self.root, self.routes, catalog_root=self.catalogs,
            translation_sources={'cases/camera/': (self.source, self.chinese)})
        self.assertFalse(result['published']['es'])
        self.assertEqual(result['unavailable']['es'][0]['reason'], 'missing-message')
        self.assertFalse((self.root / 'es/cases/camera/index.html').exists())
        self.assertEqual(result['published']['fr'], ['cases/camera/'])

    def test_changed_current_source_still_invalidates_reviewed_current_translation(self):
        english, chinese = self.prepare_current_spanish()
        (self.root / 'zh-cn/cases/camera/index.html').write_text(chinese + '更新', encoding='utf8')
        result = site.localize_site(self.root, self.routes, catalog_root=self.catalogs,
            translation_sources={'cases/camera/': (self.source, self.chinese)})
        self.assertFalse(result['published']['es'])
        self.assertEqual(result['unavailable']['es'][0]['reason'], 'stale-source')
        self.assertFalse((self.root / 'es/cases/camera/index.html').exists())

    def test_changed_baseline_still_invalidates_deferred_locale_editions(self):
        # This catalog targets a deferred pair, not a still-matching current pair.
        (self.root / 'cases/camera/index.html').write_text(self.source + '<!-- newer current edition -->', encoding='utf8')
        result = site.localize_site(self.root, self.routes, catalog_root=self.catalogs,
            translation_sources={'cases/camera/': (self.source, self.chinese + '基线事实更新')})
        for language in LOCALES:
            self.assertFalse(result['published'][language])
            self.assertEqual(result['unavailable'][language][0]['reason'], 'stale-source')
            self.assertFalse((self.root / language.lower() / 'cases/camera/index.html').exists())

    def test_equal_editions_do_not_append_a_language_precedence_notice(self):
        source = self.source.replace('<body data-language-home>', '<body data-language-home data-equal-editions>')
        (self.root / 'cases/camera/index.html').write_text(source, encoding='utf8')
        for language in LOCALES:
            path = self.catalogs / (language + '.json')
            catalog = json.loads(path.read_text('utf8'))
            catalog['pages']['cases/camera/']['englishSha256'] = source_signature(source)
            path.write_text(json.dumps(catalog), encoding='utf8')
        result = self.publish()
        for language in LOCALES:
            self.assertEqual(result['published'][language], ['cases/camera/'])
            html = (self.root / language.lower() / 'cases/camera/index.html').read_text('utf8')
            self.assertNotIn('class="translation-notice"', html)

    def test_ordinary_editions_keep_their_translation_notice(self):
        self.publish()
        html = (self.root / 'fr/cases/camera/index.html').read_text('utf8')
        self.assertIn('class="translation-notice"', html)

    def test_missing_message_does_not_publish_an_english_fallback_at_a_locale_url(self):
        path = self.catalogs / 'es.json'
        data = json.loads(path.read_text('utf8'))
        del data['messages']['Original evidence']
        path.write_text(json.dumps(data), encoding='utf8')
        result = self.publish()
        self.assertFalse((self.root / 'es/cases/camera/index.html').exists())
        self.assertTrue((self.root / 'fr/cases/camera/index.html').is_file())
        self.assertEqual(result['unavailable']['es'][0]['reason'], 'missing-message')


if __name__ == '__main__':
    unittest.main()
