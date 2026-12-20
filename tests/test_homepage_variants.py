"""Explicit local homepage candidates preserve the original site by default."""
from copy import deepcopy
import hashlib
import json
import re
import unittest
import test_discovery_pilot as discovery_fixtures
from arena.reporting.overview_pages import Pages, render_pages
from pathlib import Path


def signature(catalog):
    return hashlib.sha256(json.dumps(catalog, ensure_ascii=False, sort_keys=True,
        separators=(',', ':')).encode()).hexdigest()


class HomepageVariantsTests(unittest.TestCase):
    def setUp(self):
        fixture = discovery_fixtures.DiscoveryPilotTests(); fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.catalog = fixture.catalog
        bi = lambda x: {'en': x, 'zh-CN': x}
        self.copy = dict(sourceSignature=signature(self.catalog), label=bi('Local'),
            searchTitle=bi('Title & <fixture>'), description=bi('Description'),
            heading=bi('Heading'), lead=bi('Lead'), topLinks=[dict(label=bi('Cases'),
                target=dict(kind='case',id='window-flood'))], sections=[dict(id='meaning',
                heading=bi('Meaning'), paragraphs=[dict(text=bi('Text & <fixture>'),
                    sources=[dict(kind='catalog',path='counts.liveScenarios')])],
                cards=[dict(heading=bi('Card'),text=bi('Body'),sources=[dict(kind='methodology')],
                    links=[dict(label=bi('Method'),target=dict(kind='methodology',id=''))])],
                columns=[bi('One'),bi('Two'),bi('Three')], rows=[dict(cells=[bi('A'),bi('B'),bi('C')],
                    sources=[dict(kind='methodology')])])])
        self.footnote=bi('Recorded settings; configured rules may apply.')

    def test_explicit_candidate_changes_metadata_and_copy_preserving_score_and_showcase(self):
        for lang in ('en','zh-CN'):
            page=Pages(self.catalog,lang); before=page.home()
            after=page.home(self.copy,self.footnote)
            self.assertIn('Title &amp; &lt;fixture&gt;',after)
            self.assertIn('Text &amp; &lt;fixture&gt;',after)
            for pattern in [r'<section id="agent-scores".*?</section>',r'<section id="real-tests".*?</section>']:
                self.assertEqual(re.search(pattern,before,re.S)[0],re.search(pattern,after,re.S)[0])
            self.assertLess(after.index('id="agent-scores"'),after.index('id="homepage-explanation"'))
            self.assertLess(after.index('id="homepage-explanation"'),after.index('id="real-tests"'))
            for marker in ['id="finshield-compare"','class="os-switcher"','rel="canonical"']:
                self.assertIn(marker,after)
            self.assertIn(self.footnote[lang],after)
            self.assertEqual(page.home(),before)

    def test_invalid_candidate_falls_back_to_original(self):
        page=Pages(self.catalog,'en');before=page.home()
        self.assertEqual(page.home(self.copy,None),before)
        for field in ('signature','link','source','columns','unsafe'):
            invalid=deepcopy(self.copy)
            if field=='signature':invalid['sourceSignature']='stale'
            if field=='link':invalid['topLinks'][0]['target']['id']='missing'
            if field=='source':invalid['sections'][0]['paragraphs'][0]['sources'][0]['path']='counts.missing'
            if field=='columns':invalid['sections'][0]['columns']=[]
            if field=='unsafe':invalid['topLinks'][0]['target']={'kind':'url','id':'javascript:alert(1)'}
            with self.subTest(field=field):self.assertEqual(page.home(invalid,self.footnote),before)

    def test_record_sources_resolve_fields_and_reject_missing_paths(self):
        page=Pages(self.catalog,'en');row=self.catalog['reports'][0]
        self.copy['sections'][0]['paragraphs'][0]['sources']=[dict(kind='record',path=row['path'],field='assessments.native.state')]
        self.assertIn('id="homepage-explanation"',page.home(self.copy,self.footnote))
        self.copy['sections'][0]['paragraphs'][0]['sources'][0]['path']='missing'
        self.assertEqual(page.home(self.copy,self.footnote),page.home())

    def test_snapshot_link_has_a_fixed_reviewed_revision(self):
        self.copy['topLinks'][0]['target']={'kind':'repository','id':'snapshot'}
        page=Pages(self.catalog,'en')
        self.assertIn('https://github.com/finogeeks/agent-safety-arena/tree/2842907d37343548581ee919ce42da16a33ea966',page.home(self.copy,self.footnote))

    def test_common_footnote_is_escaped(self):
        note={'en':'Scope & <fixture>','zh-CN':'范围 & <fixture>'}
        html=Pages(self.catalog,'en').home(self.copy,note)
        self.assertIn('Scope &amp; &lt;fixture&gt;',html)
        self.assertNotIn('Scope & <fixture>',html)

    def test_after_showcase_position_moves_only_complete_body_in_both_languages(self):
        for lang in ('en','zh-CN'):
            page=Pages(self.catalog,lang)
            before=page.home(self.copy,self.footnote)
            self.copy['bodyPosition']='after-showcase'
            after=page.home(self.copy,self.footnote)
            self.assertLess(after.index('id="agent-scores"'),after.index('id="real-tests"'))
            self.assertLess(after.index('id="real-tests"'),after.index('id="homepage-explanation"'))
            self.assertLess(after.index('id="homepage-explanation"'),after.index('class="evidence-notes"'))
            from arena.reporting.homepage import render_sections
            body=render_sections(page,self.copy)
            self.assertEqual(before.replace(body,''),after.replace(body,''))
            self.copy['bodyPosition']='before-showcase'
            self.assertEqual(page.home(self.copy,self.footnote),before)
            self.copy['bodyPosition']='unrecognized'
            self.assertEqual(page.home(self.copy,self.footnote),page.home())
            self.copy.pop('bodyPosition')


class ProductionHomepageTests(unittest.TestCase):
    def current_catalog(self):
        from arena.reporting.overview import make_catalog,load_roster,load_taxonomy
        root=Path(__file__).resolve().parents[1]; results=root/'results';taxonomy=load_taxonomy()
        records=[]
        for path in sorted(results.rglob('record.json')):
            record=json.loads(path.read_text())
            if taxonomy['scenarios'].get(record['scenarioId'],{}).get('publication')!='withheld':
                records.append((path,path.relative_to(results),record))
        return make_catalog(records,load_roster(root/'profiles/coverage.json'),taxonomy)

    def test_normal_render_selects_research_and_publishes_both_home_routes(self):
        import tempfile
        from arena.reporting.routes import publish_routes
        catalog=self.current_catalog();pages=render_pages(catalog)
        bundle=json.loads((Path(__file__).resolve().parents[1]/'templates/homepage-variants.json').read_text())
        for lang,source in [('en','index.html'),('zh-CN','zh-CN.html')]:
            self.assertIn(bundle['variants']['research']['heading'][lang],pages[source])
            self.assertNotEqual(pages[source],Pages(catalog,lang).home())
        with tempfile.TemporaryDirectory() as folder:
            directory=Path(folder)
            for source,html in pages.items():
                target=directory/source;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(html)
            (directory/'_redirects').write_text('')
            routes=publish_routes(directory)
            from arena.reporting.localization import localize_site,LOCALES
            localized=localize_site(directory,routes)
            for locale in LOCALES:
                self.assertIn('',localized['published'][locale],locale)
            for route in ('index.html','zh-cn/index.html'):
                self.assertIn('id="homepage-explanation"',(directory/route).read_text())

    def test_claim_binding_ignores_export_metadata_but_rejects_changed_study(self):
        catalog=self.current_catalog();catalog['exportMetadata']={'directory':'temporary-build-path'}
        self.assertIn('id="homepage-explanation"',render_pages(catalog)['index.html'])
        catalog['counts']['liveScenarios']+=1
        self.assertEqual(render_pages(catalog)['index.html'],Pages(catalog,'en').home())
        catalog['counts']['liveScenarios']-=1
        catalog['cases'][0]['categoryId']='data'
        self.assertEqual(render_pages(catalog)['index.html'],Pages(catalog,'en').home())

    def test_category_summaries_change_only_homepage_scope_copy_and_preserve_media(self):
        from html import escape
        root=Path(__file__).resolve().parents[1]
        bundle=json.loads((root/'templates/homepage-variants.json').read_text())
        variant=bundle['variants']['research'];catalog=self.current_catalog()
        self.assertEqual(set(variant.get('categorySummaries',{})),{'privacy','interaction','system','data'})
        self.assertNotIn('gifSummaries',variant)
        for language in ('en','zh-CN'):
            page=Pages(catalog,language); baseline=page.home(); rendered=page.home(variant,bundle['commonFootnote'])
            self.assertEqual(re.findall(r'<img[^>]+>',baseline),re.findall(r'<img[^>]+>',rendered))
            for category in catalog['categories']:
                summary=variant['categorySummaries'][category['id']]
                self.assertNotRegex(summary['text'][language],r'FinShield|WorkBuddy|Codex|Claude|DeepSeek')
                self.assertIn(escape(summary['text'][language]),rendered)
                self.assertIn(escape(category['description'][language]),baseline)
                category_page=page.category(category,[c for c in catalog['cases'] if c['categoryId']==category['id']],1)
                self.assertNotIn(escape(summary['text'][language]),category_page)
        invalid=deepcopy(variant);invalid['categorySummaries']['unknown']=invalid['categorySummaries'].pop('privacy')
        from arena.reporting.homepage import claim_signature
        invalid['claimSignature']=claim_signature(catalog,invalid)
        self.assertEqual(Pages(catalog,'en').home(invalid,bundle['commonFootnote']),Pages(catalog,'en').home())
