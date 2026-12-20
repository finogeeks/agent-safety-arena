"""Reviewed hub copy preserves results and falls back when claims become stale."""
from copy import deepcopy
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch
from arena.reporting.overview_pages import Pages, render_pages
from arena.reporting.homepage import claim_signature, catalog_signature
from arena.reporting.scoring import score_catalog
import test_discovery_pilot as fixtures


class HubExplanationsTests(unittest.TestCase):
    def setUp(self):
        fixture=fixtures.DiscoveryPilotTests();fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.catalog=fixture.catalog
        bi=lambda text:dict(en=text,**{'zh-CN':text})
        self.copy=dict(label=bi('Reviewed'),searchTitle=bi('Search <title>'),description=bi('Description & scope'),
            heading=bi('Heading'),lead=bi('Lead'),topLinks=[dict(label=bi('Case'),target=dict(kind='case',id='window-flood'))],
            sections=[dict(id='findings',heading=bi('Findings'),paragraphs=[dict(text=bi('Body <safe>'),
                sources=[dict(kind='catalog',path='counts.liveScenarios')])])])
        self.copy['claimSignature']=claim_signature(self.catalog,self.copy)
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'hubs.json'
        self.write()
        self.patch=patch('arena.reporting.hubs.HUB_COPY_PATH',self.path);self.patch.start();self.addCleanup(self.patch.stop)

    def write(self):
        self.path.write_text(json.dumps(dict(scoreSignature=catalog_signature(score_catalog(self.catalog)), pages=dict(privacy=self.copy,**{self.catalog['coverage'][0]['id']:self.copy}))))

    def test_category_uses_reviewed_copy_after_scores_and_preserves_original_main(self):
        from arena.reporting.hubs import apply_hub
        for lang in ('en','zh-CN'):
            page=Pages(self.catalog,lang);category=next(c for c in self.catalog['categories'] if c['id']=='privacy')
            with patch('arena.reporting.hubs.HUB_COPY_PATH',Path('/nonexistent/hubs.json')):
                before=page.category(category,self.catalog['cases'],1)
            after=page.category(category,self.catalog['cases'],1)
            self.assertIn('Body &lt;safe&gt;',after)
            self.assertIn('Search &lt;title&gt;',after)
            self.assertNotIn('<safe>',after)
            self.assertIn('<meta name="description" content="Description &amp; scope">', after)
            self.assertIn('<meta property="og:title" content="Search &lt;title&gt; · Agent Safety Arena">', after)
            schema=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',after,re.S)[1])
            self.assertEqual(schema['name'], 'Search <title>')
            self.assertEqual(schema['description'], 'Description & scope')
            old_intro=re.search(r'<section class="page-intro">.*?</section>',before,re.S)[0]
            new_intro=re.search(r'<section class="page-intro">.*?</section>',after,re.S)[0]
            original_main=re.search(r'<main>(.*?)</main>',before,re.S)[1]
            from arena.reporting.hubs import explanation
            body=explanation(page,self.copy,'')
            self.assertEqual(re.search(r'<main>(.*?)</main>',after,re.S)[1].replace(new_intro,old_intro,1).replace(body,'',1),original_main)
            self.assertIn('id="hub-explanation"',after)
            self.assertLess(after.index('id="hub-explanation"'),after.index('class="panel discovery-index"'))
            self.assertNotIn('id="hub-explanation"',page.category(category,[],2))

    def test_agent_aliases_keep_canonical_expansion_and_relative_links(self):
        agent=self.catalog['coverage'][0]
        for lang in ('en','zh-CN'):
            page=Pages(self.catalog,lang)
            for category in (None,'privacy','interaction','system','data'):
                with patch('arena.reporting.hubs.HUB_COPY_PATH',Path('/nonexistent/hubs.json')):
                    before=page.agent_score(agent,category)
                after=page.agent_score(agent,category)
                self.assertIn('href="../../cases/window-flood/',after)
                self.assertEqual(re.findall(r'<link rel="canonical"[^>]+>',before),re.findall(r'<link rel="canonical"[^>]+>',after))
                self.assertEqual(re.findall(r'<details id="[^"]+"[^>]*>',before),re.findall(r'<details id="[^"]+"[^>]*>',after))
                self.assertLess(after.index('id="hub-explanation"'),after.index('<details class="evidence-notes"'))
                old_intro=re.search(r'<section class="page-intro">.*?</section>',before,re.S)[0]
                new_intro=re.search(r'<section class="page-intro">.*?</section>',after,re.S)[0]
                from arena.reporting.hubs import explanation
                restored=re.search(r'<main>(.*?)</main>',after,re.S)[1].replace(new_intro,old_intro,1).replace(explanation(page,self.copy,'../../'),'',1)
                self.assertEqual(restored,re.search(r'<main>(.*?)</main>',before,re.S)[1])

    def test_baseline_renderer_keeps_current_evidence_for_deferred_locales(self):
        selected=render_pages(self.catalog)
        baseline=render_pages(self.catalog, select_hubs=False)
        self.assertIn('id="hub-explanation"', selected['privacy.html'])
        self.assertNotIn('id="hub-explanation"', baseline['privacy.html'])
        self.assertEqual(selected['cases/window-flood/index.html'], baseline['cases/window-flood/index.html'])
        self.assertEqual(selected['agents/kilo/index.html'], baseline['agents/kilo/index.html'])
        changed=deepcopy(self.catalog);changed['counts']['liveScenarios']+=1
        self.assertNotIn('id="hub-explanation"', render_pages(changed)['privacy.html'])

    def test_invalid_missing_or_stale_claims_keep_original(self):
        from arena.reporting.hubs import apply_hub
        page=Pages(self.catalog,'en');original='<main>unchanged</main>'
        self.assertEqual(apply_hub(page,original,'unreviewed','privacy.html'),original)
        for field in ('claim','target','source','malformed'):
            with self.subTest(field=field):
                copy=deepcopy(self.copy)
                if field=='claim':copy['claimSignature']='stale'
                if field=='target':copy['topLinks'][0]['target']['id']='missing'
                if field=='source':copy['sections'][0]['paragraphs'][0]['sources'][0]['path']='missing'
                if field=='malformed':copy=[]
                self.path.write_text(json.dumps(dict(scoreSignature=catalog_signature(score_catalog(self.catalog)), pages=dict(privacy=copy))))
                self.assertEqual(apply_hub(page,original,'privacy','privacy.html'),original)
        self.write();changed=deepcopy(self.catalog);changed['counts']['liveScenarios']+=1
        self.assertEqual(apply_hub(Pages(changed,'en'),original,'privacy','privacy.html'),original)
        self.path.write_text('{invalid')
        self.assertEqual(apply_hub(page,original,'privacy','privacy.html'),original)

    def test_changed_score_eligibility_falls_back_even_when_declared_claims_are_unchanged(self):
        from arena.reporting.hubs import selected_hub
        for field in ('archive', 'model', 'phase', 'run'):
            changed=deepcopy(self.catalog)
            row=changed['reports'][0]
            if field=='archive':row['archived']=True
            if field=='model':row['models']['native']['model']='different-model'
            if field=='phase':row['phase']='development' if row['phase']=='formal' else 'formal'
            if field=='run':row['runIds']['native']='changed-run-identity'
            changed.update(score_catalog(changed))
            with self.subTest(field=field):
                self.assertEqual(claim_signature(changed,self.copy), self.copy['claimSignature'])
                self.assertIsNone(selected_hub(Pages(changed,'en'),'privacy'))

    def test_export_metadata_does_not_invalidate_source_bound_copy(self):
        from arena.reporting.hubs import selected_hub
        self.catalog['generatedAt']='changed export timestamp'
        self.assertIsNotNone(selected_hub(Pages(self.catalog,'en'),'privacy'))
