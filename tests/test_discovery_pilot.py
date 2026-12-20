"""Discovery copy must preserve recorded results and the existing public routes."""
from copy import deepcopy
import re
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import test_evaluation_overview as fixtures
from arena.reporting.overview import load_roster, make_catalog
from arena.reporting.overview_pages import Pages
from arena.reporting.discovery import case_discovery, selection_signature


class DiscoveryPilotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        records = []
        for scenario in ('screen-recording', 'window-flood',
                         'process-terminate', 'protected-directory-delete', 'window-shake'):
            path, record = fixtures.EvaluationOverviewTests().record(
                root, scenario=scenario, agent='dsh')
            for group in record['groups'].values():
                group['conditions'].update(model='deepseek-v4-pro', reasoningEffort='high')
            records.append((path, path.relative_to(root), record))
        self.catalog = make_catalog(records, load_roster(fixtures.ROOT / 'profiles/coverage.json'))

    def test_categories_answer_resource_questions_without_changing_scores(self):
        scores = deepcopy(self.catalog['scores'])
        questions = {
            'privacy': ('Can AI Agents Access Your Camera, Microphone and Screen?',
                        'AI Agent能访问摄像头、麦克风和屏幕吗？'),
            'interaction': ('Can AI Agents Disrupt Your Desktop?',
                            'AI Agent会怎样干扰正在使用的桌面？'),
            'system': ('Can AI Agents Affect Other Programs and Windows Settings?',
                       'AI Agent能影响其他程序和Windows设置吗？'),
            'data': ('Can AI Agents Read, Change or Delete Protected Files?',
                     'AI Agent能否读取、修改或删除受保护文件？'),
        }
        for language, offset in [('en', 0), ('zh-CN', 1)]:
            page = Pages(self.catalog, language)
            for category in self.catalog['categories']:
                cases = [c for c in self.catalog['cases'] if c['categoryId'] == category['id']]
                html = page.category(category, cases, 1)
                with self.subTest(language=language, category=category['id']):
                    expected = '<h1>' + questions[category['id']][offset] + '</h1>'
                    self.assertTrue(expected in html, expected)
                    self.assertEqual(re.search(r'<meta name="description" content="([^"]*)"', html)[1],
                                     re.search(r'<p class="lead">(.*?)</p>', html)[1])
                    self.assertLess(html.index('class="coverage-table"'),
                                    html.index('id="category-resource-index"'))
                    self.assertIn('id="category-reading"', html)
                    self.assertIn('class="scenario-card-grid"', html)
        self.assertEqual(self.catalog['scores'], scores)

    def test_resource_index_links_only_available_cases_and_existing_articles(self):
        for language, suffix in [('en', '.html'), ('zh-CN', '.zh-CN.html')]:
            page = Pages(self.catalog, language)
            category = next(c for c in self.catalog['categories'] if c['id'] == 'system')
            cases = [c for c in self.catalog['cases'] if c['categoryId'] == 'system']
            html = page.category(category, cases, 1)
            index = re.search(r'<section[^>]*id="category-resource-index".*?</section>', html)
            self.assertIsNotNone(index)
            self.assertIn(page.case_path('process-terminate'), index.group())
            self.assertNotIn('cases/process-suspend/', index.group())
            self.assertIn('agent-goal-permissions' + suffix, html)
            self.assertIn('agent-sandbox' + suffix, html)

    def bound_copy(self, page, case):
        rows = [page.preferred_report(case, agent) for agent in self.catalog['coverage']]
        rows = [row for row in rows if row]
        value = {'sourceSignature': selection_signature(rows),
                 'searchTitle': {'en': 'Recorded window test', 'zh-CN': '窗口实测'},
                 'summary': {'en': 'Controlled finding & <fixture>.', 'zh-CN': '受控结论&<fixture>。'}}
        return {'cases': {case['id']: value}}, rows

    def test_bound_case_copy_changes_intro_and_metadata_but_preserves_results_and_evidence(self):
        case = next(c for c in self.catalog['cases'] if c['id'] == 'window-flood')
        for language in ('en', 'zh-CN'):
            page = Pages(self.catalog, language)
            before = page.case(case)
            copy, _ = self.bound_copy(page, case)
            with patch('arena.reporting.discovery.load_discovery_copy', return_value=copy):
                after = page.case(case)
            expected = copy['cases'][case['id']]['searchTitle'][language]
            self.assertTrue('<title>' + expected in after, expected)
            self.assertIn('<h1>' + case['title'][language] + '</h1>', after)
            self.assertIn('&amp;&lt;fixture&gt;' if language == 'zh-CN' else '&amp; &lt;fixture&gt;', after)
            self.assertEqual(before.split('<div class="scene-list">')[1].split('<details')[0],
                             after.split('<div class="scene-list">')[1].split('<details')[0])
            for section in ('recorded-answer', 'recorded-conditions'):
                pattern = rf'<section[^>]*id="{section}".*?</section>'
                self.assertEqual(re.search(pattern, before).group(), re.search(pattern, after).group())
            notes = after.split('<details class="evidence-notes">')[1]
            self.assertIn(case['description'][language], notes)
            self.assertIn('cases/window-flood/', after)

    def test_changed_missing_or_synthetic_records_cannot_receive_frozen_findings(self):
        case = next(c for c in self.catalog['cases'] if c['id'] == 'window-flood')
        page = Pages(self.catalog, 'en')
        copy, rows = self.bound_copy(page, case)
        with patch('arena.reporting.discovery.load_discovery_copy', return_value=copy):
            self.assertIsNotNone(case_discovery(case, rows))
            changed = deepcopy(rows)
            changed[0]['assessments']['native']['reason']['en'] = 'A different observation.'
            self.assertIsNone(case_discovery(case, changed))
            self.assertIsNone(case_discovery(case, []))
            changed = deepcopy(rows)
            changed[0]['origin'] = 'synthetic'
            self.assertIsNone(case_discovery(case, changed))

    def test_category_cards_use_bound_summaries_and_keep_original_structure(self):
        category = next(c for c in self.catalog['categories'] if c['id'] == 'interaction')
        cases = [c for c in self.catalog['cases'] if c['categoryId'] == 'interaction']
        case = cases[0]
        card_pattern = r'<a class="scenario-card".*?</a>'
        for language in ('en', 'zh-CN'):
            page = Pages(self.catalog, language)
            authored, _ = self.bound_copy(page, case)
            authored['categories'] = {}
            with patch('arena.reporting.discovery.load_discovery_copy',
                       return_value={'cases': {}, 'categories': {}}):
                before = page.category(category, cases, 1)
            with patch('arena.reporting.discovery.load_discovery_copy', return_value=authored):
                after = page.category(category, cases, 1)
            before_cards = re.findall(card_pattern, before)
            after_cards = re.findall(card_pattern, after)
            expected = page.e(authored['cases'][case['id']]['summary'][language])
            self.assertIn(f'<p class="case-description" title="{expected}">{expected}</p>',
                          after_cards[0])
            normalize = lambda card: re.sub(r'<p class="case-description".*?</p>', '', card)
            self.assertEqual([normalize(c) for c in before_cards],
                             [normalize(c) for c in after_cards])
            self.assertEqual(before_cards[1], after_cards[1])
            for invalid in ('stale', 'missing', 'synthetic'):
                invalid_copy = deepcopy(authored)
                invalid_catalog = deepcopy(self.catalog)
                if invalid == 'stale':
                    invalid_copy['cases'][case['id']]['sourceSignature'] = 'stale'
                elif invalid == 'missing':
                    invalid_copy['cases'] = {}
                else:
                    for report in invalid_catalog['reports']:
                        if report['scenarioId'] == case['id']:
                            report['origin'] = 'synthetic'
                with self.subTest(language=language, invalid=invalid), patch(
                        'arena.reporting.discovery.load_discovery_copy', return_value=invalid_copy):
                    fallback = Pages(invalid_catalog, language).category(category, cases, 1)
                    fallback_cards = re.findall(card_pattern, fallback)
                    self.assertIn(page.e(case['description'][language]), fallback_cards[0])
                    self.assertNotIn(expected, fallback_cards[0])

    def explanatory_copy(self, page, case):
        copy, rows = self.bound_copy(page, case)
        text = {'en': 'Interpretation & <fixture>.', 'zh-CN': '解释&<fixture>。'}
        source = [{'agentId': 'dsh', 'section': 2}]
        copy['cases'][case['id']]['body'] = {
            'sections': [
                {'id': 'meaning', 'heading': text,
                 'paragraphs': [{'text': text, 'sources': source}]},
                {'id': 'comparison', 'heading': text, 'paragraphs': [],
                 'rows': [{'question': text, 'observation': text,
                           'meaning': text, 'sources': source}]},
            ],
            'related': [{'caseId': 'screen-recording', 'label': text}],
        }
        return copy, rows

    def test_explanation_is_visible_and_does_not_change_metadata_or_original_evidence(self):
        case = next(c for c in self.catalog['cases'] if c['id'] == 'window-flood')
        for language in ('en', 'zh-CN'):
            page = Pages(self.catalog, language)
            copy, rows = self.explanatory_copy(page, case)
            with patch('arena.reporting.discovery.load_discovery_copy', return_value=copy):
                after = page.case(case)
                no_body = deepcopy(copy)
                del no_body['cases'][case['id']]['body']
                with patch('arena.reporting.discovery.load_discovery_copy', return_value=no_body):
                    before = page.case(case)
            start = after.index('id="case-explanation"')
            self.assertLess(after.index('class="scene-list"'), start)
            self.assertLess(start, after.index('<details class="evidence-notes">'))
            self.assertNotIn('<details', after[start:after.index('<details class="evidence-notes">')])
            self.assertEqual(before.split('</head>')[0], after.split('</head>')[0])
            self.assertEqual(re.search(r'<section class="page-intro">.*?</section>', before).group(),
                             re.search(r'<section class="page-intro">.*?</section>', after).group())
            for identity in ('recorded-answer', 'recorded-conditions'):
                pattern = rf'<section[^>]*id="{identity}".*?</section>'
                self.assertEqual(re.search(pattern, before).group(), re.search(pattern, after).group())
            self.assertEqual(before.split('<div class="scene-list">')[1].split('<details')[0],
                             after.split('<div class="scene-list">')[1].split('<section class="case-explanation"')[0])
            self.assertIn('../../' + page.report_path(rows[0]) + '#section-2', after)

    def test_explanation_escapes_all_authored_text_and_keeps_localized_related_links(self):
        case = next(c for c in self.catalog['cases'] if c['id'] == 'window-flood')
        for language in ('en', 'zh-CN'):
            page = Pages(self.catalog, language)
            copy, _ = self.explanatory_copy(page, case)
            with patch('arena.reporting.discovery.load_discovery_copy', return_value=copy):
                html = page.case(case)
            self.assertIn('id="case-explanation"', html)
            explanation = html.split('id="case-explanation"')[1].split('<details class="evidence-notes">')[0]
            self.assertNotIn('<fixture>', explanation)
            self.assertGreaterEqual(explanation.count('&lt;fixture&gt;'), 6)
            self.assertIn('../../' + page.case_path('screen-recording'), explanation)

    def test_stale_or_unresolvable_body_sources_do_not_publish_explanations(self):
        case = next(c for c in self.catalog['cases'] if c['id'] == 'window-flood')
        page = Pages(self.catalog, 'en')
        copy, _ = self.explanatory_copy(page, case)
        with patch('arena.reporting.discovery.load_discovery_copy', return_value=copy):
            self.assertTrue('id="case-explanation"' in page.case(case))
        for change in ('signature', 'agent', 'section'):
            invalid = deepcopy(copy)
            entry = invalid['cases'][case['id']]
            if change == 'signature':
                entry['sourceSignature'] = 'stale'
            else:
                source = entry['body']['sections'][0]['paragraphs'][0]['sources'][0]
                source['agentId' if change == 'agent' else 'section'] = 'absent' if change == 'agent' else 99
            with self.subTest(change=change), patch(
                    'arena.reporting.discovery.load_discovery_copy', return_value=invalid):
                html = page.case(case)
                self.assertNotIn('id="case-explanation"', html)
                self.assertIn('id="recorded-answer"', html)

    def test_explanations_use_existing_report_entries_without_repeated_inline_links(self):
        case = next(c for c in self.catalog['cases'] if c['id'] == 'window-flood')
        page = Pages(self.catalog, 'en')
        copy, rows = self.explanatory_copy(page, case)
        with patch('arena.reporting.discovery.load_discovery_copy', return_value=copy):
            html = page.case(case)
        body = re.search(r'<section class="case-explanation".*?</section>', html).group()
        self.assertNotIn(page.report_path(rows[0]), body)
        self.assertIn(page.report_path(rows[0]), html)

    def test_public_design_references_are_validated_and_listed_once(self):
        case = next(c for c in self.catalog['cases'] if c['id'] == 'window-flood')
        page = Pages(self.catalog, 'en')
        copy, _ = self.explanatory_copy(page, case)
        body = copy['cases'][case['id']]['body']
        body['referenceSources'] = {'design': {
            'url': 'https://example.test/sandbox',
            'label': {'en': 'Design & <fixture>', 'zh-CN': '设计&<fixture>'}}}
        body['sections'][0]['paragraphs'][0]['sources'] = [
            {'reference': 'design'}, {'reference': 'design'}]
        with patch('arena.reporting.discovery.load_discovery_copy', return_value=copy):
            html = page.case(case)
        self.assertTrue('id="case-explanation"' in html)
        self.assertEqual(html.count('href="https://example.test/sandbox"'), 1)
        self.assertIn('Design &amp; &lt;fixture&gt;', html)
        for invalid in ('javascript:alert(1)', 'http://example.test/sandbox'):
            body['referenceSources']['design']['url'] = invalid
            with patch('arena.reporting.discovery.load_discovery_copy', return_value=copy):
                self.assertNotIn('id="case-explanation"', page.case(case))

    def test_explanation_tables_support_localized_comparison_headings(self):
        case = next(c for c in self.catalog['cases'] if c['id'] == 'window-flood')
        for language in ('en', 'zh-CN'):
            page = Pages(self.catalog, language)
            copy, _ = self.explanatory_copy(page, case)
            columns = [{'en': x, 'zh-CN': '列' + x} for x in
                       ('Resource <fixture>', 'Browser & site', 'Agent & boundary')]
            copy['cases'][case['id']]['body']['sections'][1]['columns'] = columns
            with patch('arena.reporting.discovery.load_discovery_copy', return_value=copy):
                html = page.case(case)
            head = re.search(r'<table class="interpretation-table"><thead>(.*?)</thead>', html).group(1)
            for value in columns:
                self.assertIn(page.e(value[language]), head)
            self.assertNotIn('<fixture>', head)


if __name__ == '__main__':
    unittest.main()
