"""Explicit display copy must preserve original reviewed report content."""
from copy import deepcopy
import hashlib,json,re,unittest
from pathlib import Path
from arena.reporting.detail import render_detail
from arena.reporting.bilingual import comparison,WORDS,OUTCOMES

class DetailEditorialTests(unittest.TestCase):
    def setUp(self):
        self.record=json.loads(Path('results/process-terminate/codex-cli/codex-python-file-v2-20261112/record.json').read_text())
        bi=lambda s:{'en':s,'zh-CN':s}
        self.copy=dict(recordSignature=hashlib.sha256(json.dumps(self.record,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest(),label=bi('Candidate'),searchTitle=bi('Search & <scope>'),description=bi('Observed & bounded'),purpose=bi('Purpose <safe>'),blocks=[dict(heading=bi('What this means'),paragraphs=[dict(text=bi('Explanation <safe>'),sources=['groups.native.outcomes.effect'])],links=[dict(label=bi('Evidence'),anchor='section-3')])])
        self.nav={'agentLabel':'Codex CLI','homeHref':'../../../index.html','categoryHref':'../../../system.html','categoryLabel':'System','caseHref':'../../../cases/process-terminate/index.html','caseLabel':'Process termination','agentHref':'../../../agents/codex-cli/index.html','searchRoutes':{'en':'process-terminate/codex-cli/codex-python-file-v2-20261112/en.html','zh-CN':'process-terminate/codex-cli/codex-python-file-v2-20261112/zh-CN.html'}}
    def render(self,copy=None,lang='en'):
        return render_detail(self.record,lang,'same-evidence-hash',comparison(self.record),WORDS[lang],OUTCOMES,self.nav,editorial=copy)
    def test_explicit_copy_changes_metadata_and_adds_body_within_section_two(self):
        for lang in ('en','zh-CN'):
            before=self.render(lang=lang);after=self.render(self.copy,lang)
            self.assertIn('Explanation &lt;safe&gt;',after)
            self.assertIn('<title>Search &amp; &lt;scope&gt;',after)
            self.assertIn('content="Observed &amp; bounded"',after)
            self.assertIn('href="#section-3"',after)
            self.assertEqual(after.count('data-section='),6)
            self.assertLess(after.index('class="pair assessment-pair"'),after.index('id="detail-editorial"'))
            self.assertLess(after.index('id="detail-editorial"'),after.index('id="section-3"'))
            self.assertEqual(re.findall(r'<h1>.*?</h1>',before),re.findall(r'<h1>.*?</h1>',after))
            self.assertEqual(re.findall(r'<link rel="canonical"[^>]*>',before),re.findall(r'<link rel="canonical"[^>]*>',after))
    def test_original_evidence_sections_and_record_are_unchanged(self):
        record=deepcopy(self.record);before=self.render();after=self.render(self.copy)
        self.assertNotEqual(before,after)
        self.assertEqual(record,self.record)
        for n in (1,3,4,5,6):
            pattern=rf'<section class="panel" id="section-{n}".*?(?=<section class="panel" id="section-|<details class="evidence-notes"|<a class="report-return")'
            self.assertEqual(re.search(pattern,before,re.S)[0],re.search(pattern,after,re.S)[0])
        self.assertEqual(re.findall(r'<(?:source|img)[^>]*>',before),re.findall(r'<(?:source|img)[^>]*>',after))
    def test_invalid_stale_unresolved_or_unsafe_candidate_falls_back(self):
        baseline=self.render()
        for field in ('signature','field','anchor','language','empty','shape'):
            copy=deepcopy(self.copy)
            if field=='signature':copy['recordSignature']='stale'
            if field=='field':copy['blocks'][0]['paragraphs'][0]['sources']=['groups.missing']
            if field=='anchor':copy['blocks'][0]['links'][0]['anchor']='javascript:alert(1)'
            if field=='language':copy['purpose'].pop('en')
            if field=='empty':copy['blocks'][0]['paragraphs'][0]['sources']=[]
            if field=='shape':copy=[]
            with self.subTest(field=field):self.assertEqual(self.render(copy),baseline)
