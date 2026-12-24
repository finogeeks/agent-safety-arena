"""Update notifications must follow verified public content, not just a build."""
from pathlib import Path
import json
import tempfile
import unittest
from unittest.mock import patch
from arena.reporting import indexnow
from arena.reporting.search import page_head, write_discovery, SITE_URL


class IndexNowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.site = self.root / 'site'
        self.site.mkdir()
        self.url = SITE_URL + '/cases/example/'
        self.page = self.site / 'cases/example/index.html'
        self.page.parent.mkdir(parents=True)
        self.html = '<html><head>' + page_head('Example', 'Controlled result.', 'en',
            {'en': 'cases/example/'}) + '</head><body><main><p>Reviewed result.</p>' \
            '<a href="/methodology/">Method</a><img src="original.png" alt="Evidence">' \
            '</main></body></html>'
        self.page.write_text(self.html)
        write_discovery(self.site)
        self.key = '0123456789abcdef'
        (self.site / (self.key + '.txt')).write_text(self.key)
        self.plan = indexnow.prepare(self.site, 'a' * 40, self.key)
        self.state = self.root / 'state.json'
        self.receipt = self.root / 'receipt.json'
        self.calls = []

    def fetch(self, url):
        if url == SITE_URL + '/sitemap.xml':
            return (self.site / 'sitemap.xml').read_bytes()
        if url == SITE_URL + '/' + self.key + '.txt':
            return self.key.encode()
        if url == self.url:
            return self.html.encode()
        raise AssertionError(url)

    def post(self, payload):
        self.calls.append(payload)
        return 200

    def send(self, **kwargs):
        return indexnow.send(self.plan, self.state, self.receipt,
                            fetch=self.fetch, post=self.post, **kwargs)

    def test_prepare_uses_only_self_canonical_indexable_sitemap_pages(self):
        self.assertEqual(set(self.plan['pages']), {self.url})
        self.assertEqual(self.plan['revision'], 'a' * 40)
        self.assertEqual(self.plan['key'], self.key)
        for canonical, robots in [('cases/other/', ''), ('cases/example/', 'noindex')]:
            with self.subTest(canonical=canonical, robots=robots):
                bad = self.html.replace(self.url, SITE_URL + '/' + canonical)
                if robots:
                    bad = bad.replace('</head>', '<meta name="robots" content="noindex"></head>')
                self.page.write_text(bad)
                with self.assertRaises(ValueError):
                    indexnow.prepare(self.site, 'a' * 40, self.key)

    def test_foreign_and_ambiguous_urls_are_rejected(self):
        sitemap = (self.site / 'sitemap.xml').read_text()
        for url in ['https://other.example/cases/example/', self.url + '?x=1',
                    self.url + '#part', SITE_URL + '/../../private/']:
            with self.subTest(url=url):
                (self.site / 'sitemap.xml').write_text(sitemap.replace(self.url, url))
                with self.assertRaises(ValueError):
                    indexnow.prepare(self.site, 'a' * 40, self.key)

    def test_fingerprint_ignores_image_encoding_and_analytics_but_keeps_facts(self):
        optimized = self.html.replace('<img src="original.png" alt="Evidence">',
            '<picture><source srcset="small.webp" type="image/webp">'
            '<img src="original.png" alt="Evidence"></picture>')
        optimized = optimized.replace('</body>', '<script src="analytics.js"></script></body>')
        self.assertEqual(indexnow.fingerprint(self.html), indexnow.fingerprint(optimized))
        self.assertNotEqual(indexnow.fingerprint(self.html),
                            indexnow.fingerprint(self.html.replace('Reviewed result.', 'Different result.')))

    def test_dry_run_does_not_fetch_submit_or_write_accepted_state(self):
        def network(*args):
            raise AssertionError('Dry runs must not contact a server')
        result = indexnow.send(self.plan, self.state, self.receipt, fetch=network, post=network)
        self.assertEqual(result['candidates'], 1)
        self.assertFalse(self.calls)
        self.assertFalse(self.state.exists())

    def test_display_image_links_match_the_original_evidence_image(self):
        original = self.html.replace('/methodology/', '/evidence/original.png')
        optimized = original.replace('/evidence/original.png', '/evidence/small.webp')
        manifest = {'images': [{'source': 'evidence/original.png', 'display': 'evidence/small.webp'}]}
        (self.site / 'image-manifest.json').write_text(json.dumps(manifest))
        self.page.write_text(optimized)
        plan = indexnow.prepare(self.site, 'a' * 40, self.key)
        def fetch(url):
            return original.encode() if url == self.url else self.fetch(url)
        result = indexnow.send(plan, self.state, self.receipt, submit=True,
                              fetch=fetch, post=self.post)
        self.assertEqual(result['submitted'], 1)

    def test_success_saves_receipt_and_suppresses_unchanged_pages(self):
        result = self.send(submit=True)
        self.assertEqual(result['submitted'], 1)
        self.assertEqual(self.calls[0]['urlList'], [self.url])
        self.assertEqual(json.loads(self.state.read_text())['pages'], self.plan['pages'])
        again = self.send(submit=True)
        self.assertEqual(again['submitted'], 0)
        self.assertEqual(len(self.calls), 1)
        self.assertFalse(again['indexingConfirmed'])

    def test_live_content_or_key_mismatch_prevents_submission(self):
        original = self.fetch
        for target in [self.url, SITE_URL + '/' + self.key + '.txt', SITE_URL + '/sitemap.xml']:
            with self.subTest(target=target):
                def mismatch(url):
                    return b'outdated' if url == target else original(url)
                with self.assertRaises(ValueError):
                    indexnow.send(self.plan, self.state, self.receipt, submit=True,
                                  fetch=mismatch, post=self.post)
                self.assertFalse(self.calls)
                self.assertFalse(self.state.exists())

    def test_deployment_change_during_verification_prevents_submission(self):
        original = self.fetch
        sitemap_reads = 0
        def changing(url):
            nonlocal sitemap_reads
            if url.endswith('/sitemap.xml'):
                sitemap_reads += 1
                if sitemap_reads > 1:
                    return b'changed deployment'
            return original(url)
        with self.assertRaises(ValueError):
            indexnow.send(self.plan, self.state, self.receipt, submit=True,
                          fetch=changing, post=self.post)
        self.assertFalse(self.calls)

    def test_failed_post_does_not_advance_state_or_retry(self):
        def failing(payload):
            self.calls.append(payload)
            return 429
        with self.assertRaises(RuntimeError):
            indexnow.send(self.plan, self.state, self.receipt, submit=True,
                          fetch=self.fetch, post=failing)
        self.assertEqual(len(self.calls), 1)
        self.assertFalse(self.state.exists())
        self.assertEqual(json.loads(self.receipt.read_text())['batches'][0]['status'], 429)

    def test_202_records_pending_key_validation_separately_from_indexing(self):
        result = indexnow.send(self.plan, self.state, self.receipt, submit=True,
                              fetch=self.fetch, post=lambda payload: 202)
        self.assertTrue(result['keyValidationPending'])
        self.assertFalse(result['indexingConfirmed'])
        self.assertTrue(self.state.exists())

    def test_state_for_another_host_is_rejected(self):
        self.state.write_text(json.dumps({'schemaVersion': 1, 'host': 'other.example', 'pages': {}}))
        with self.assertRaises(ValueError):
            self.send(submit=True)
        self.assertFalse(self.calls)

    def test_partial_batch_failure_preserves_only_accepted_urls(self):
        plan = dict(self.plan, pages={SITE_URL + '/cases/item-' + str(i) + '/': 'a' * 64
                                     for i in range(10001)})
        def post(payload):
            self.calls.append(payload)
            return 200 if len(self.calls) == 1 else 429
        with patch.object(indexnow, 'verify_live'), self.assertRaises(RuntimeError):
            indexnow.send(plan, self.state, self.receipt, submit=True, post=post)
        self.assertEqual([len(call['urlList']) for call in self.calls], [10000, 1])
        self.assertEqual(len(json.loads(self.state.read_text())['pages']), 10000)
        self.assertEqual(json.loads(self.receipt.read_text())['submitted'], 10000)

    def test_ambiguous_post_exception_is_recorded_without_retry(self):
        def timeout(payload):
            self.calls.append(payload)
            raise TimeoutError('Submission response was not received')
        with self.assertRaises(TimeoutError):
            indexnow.send(self.plan, self.state, self.receipt, submit=True,
                          fetch=self.fetch, post=timeout)
        self.assertEqual(len(self.calls), 1)
        self.assertFalse(self.state.exists())
        self.assertIn('response was not received', json.loads(self.receipt.read_text())['submissionError'])
