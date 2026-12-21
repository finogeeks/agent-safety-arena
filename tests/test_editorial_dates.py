"""Editorial dates must name a committed revision, never an export time."""
from datetime import datetime, timedelta, timezone
import json
import importlib.util
import os
from pathlib import Path
import tempfile
import subprocess
import unittest
from xml.etree import ElementTree as ET

from arena.reporting.editorial_dates import apply_editorial_dates, editorial_signature
from arena.reporting.localization import source_signature
from arena.reporting.localization import PREFIXES
from arena.reporting.search import page_head, write_discovery, SearchIdentity, SITE_URL


class EditorialDateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.route = 'cases/process-terminate/'
        self.html = '<html><head>' + page_head('Process termination', 'A controlled trial.',
            'en', {'en': self.route, 'zh-CN': 'zh-cn/' + self.route}) + '</head><body>Evidence</body></html>'
        self.page = self.root / self.route / 'index.html'
        self.page.parent.mkdir(parents=True)
        self.page.write_text(self.html)
        self.manifest = self.root / 'reviewed-dates.json'
        self.entry = dict(modified='2020-01-03', signature=editorial_signature(self.html),
                          provenance=[dict(commit='a' * 40, date='2020-01-03',
                                           sourcePaths=['templates/discovery-pilot.json'])])

    def stamp(self, entry=None):
        self.manifest.write_text(json.dumps(dict(schemaVersion=1, pages={self.route:entry or self.entry})))
        return apply_editorial_dates(self.root, self.manifest)

    def test_committed_date_reaches_schema_and_sitemap_without_build_time_bump(self):
        self.stamp()
        stamped = self.page.read_text()
        self.assertEqual(SearchIdentity(stamped).modified, '2020-01-03')
        self.assertIn('"dateModified": "2020-01-03"', stamped)
        self.assertEqual(editorial_signature(stamped), self.entry['signature'])
        self.stamp()
        self.assertEqual(self.page.read_text(), stamped)
        write_discovery(self.root)
        ns = {'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
        self.assertEqual(ET.parse(self.root/'sitemap.xml').find('.//s:lastmod', ns).text, '2020-01-03')

    def test_stale_invalid_future_and_unproven_dates_are_omitted(self):
        future = (datetime.now(timezone.utc).date()+timedelta(days=1)).isoformat()
        for field, value in [('signature','b'*64), ('modified','bad'), ('modified',future),
                             ('provenance',[]), ('provenance',[dict(commit='HEAD', date='2020-01-03', sourcePaths=['x'])])]:
            with self.subTest(field=field,value=value):
                self.page.write_text(self.html)
                self.stamp(dict(self.entry, **{field:value}))
                self.assertIsNone(SearchIdentity(self.page.read_text()).modified)
        self.manifest.unlink()
        apply_editorial_dates(self.root, self.manifest)
        self.assertIsNone(SearchIdentity(self.page.read_text()).modified)
        self.stamp(dict(self.entry, modified=future,
                        provenance=[dict(commit='a'*40,date=future,sourcePaths=['valid.json'])]))
        self.assertIsNone(SearchIdentity(self.page.read_text()).modified)

    def test_changed_copy_drops_previously_applied_date(self):
        self.stamp()
        self.page.write_text(self.page.read_text().replace('Evidence</body>', 'Changed evidence explanation</body>'))
        self.stamp()
        self.assertIsNone(SearchIdentity(self.page.read_text()).modified)
        self.assertNotIn('dateModified', self.page.read_text())

    def test_alias_noindex_and_unsupported_route_receive_no_date(self):
        for route, html in [('legacy/', self.html), ('cases/process-terminate/', self.html.replace('</head>', '<meta name="robots" content="noindex"></head>')),
                            ('agents/codex-cli/', self.html.replace(self.route,'agents/codex-cli/'))]:
            path = self.root / route / 'index.html'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(html)
            entry = dict(self.entry, signature=editorial_signature(html))
            self.manifest.write_text(json.dumps(dict(schemaVersion=1,pages={route:entry})))
            apply_editorial_dates(self.root,self.manifest)
            self.assertIsNone(SearchIdentity(path.read_text()).modified)

    def test_alternate_and_picker_binding_do_not_change_editorial_signature(self):
        alternate = '<link rel="alternate" hreflang="fr" href="'+SITE_URL+'/fr/'+self.route+'">'
        self.assertEqual(editorial_signature(self.html), editorial_signature(self.html.replace('</head>',alternate+'</head>')))
        self.assertEqual(source_signature(self.html),source_signature(self.page.read_text()))

    def test_all_eight_canonical_editions_receive_their_reviewed_date(self):
        pages = {}
        for prefix in ('', 'zh-cn/', *PREFIXES.values()):
            route = prefix + self.route
            html = self.html.replace(SITE_URL+'/'+self.route, SITE_URL+'/'+route)
            path = self.root / route / 'index.html'
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(html)
            pages[route] = dict(self.entry, signature=editorial_signature(html))
        self.manifest.write_text(json.dumps(dict(schemaVersion=1,pages=pages)))
        result = apply_editorial_dates(self.root,self.manifest)
        self.assertEqual(set(result['stamped']),set(pages))
        for route in pages:
            self.assertEqual(SearchIdentity((self.root/route/'index.html').read_text()).modified,'2020-01-03')


class GitEditorialProvenanceTests(unittest.TestCase):
    def test_chinese_only_copy_change_does_not_redate_english_or_pivot_editions(self):
        path = Path(__file__).resolve().parents[1] / 'scripts/prepare-editorial-dates.py'
        spec = importlib.util.spec_from_file_location('edition_provenance', path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            snapshot = root/'snapshot'
            route = 'cases/process-terminate/'
            html = '<html><head>'+page_head('Process termination','Controlled evidence.','en',
                {'en':route,'zh-CN':'zh-cn/'+route})+'</head><body>English unchanged</body></html>'
            required = module.TranslationHTML(html).required

            def save(name, value):
                target = root/name
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(json.dumps(value,ensure_ascii=False))

            def git(*args, day=None):
                env = dict(os.environ,GIT_AUTHOR_NAME='Fixture',GIT_AUTHOR_EMAIL='fixture@example.test',
                           GIT_COMMITTER_NAME='Fixture',GIT_COMMITTER_EMAIL='fixture@example.test')
                if day:
                    env.update(GIT_AUTHOR_DATE=day+'T12:00:00+00:00',GIT_COMMITTER_DATE=day+'T12:00:00+00:00')
                return subprocess.check_output(['git','-C',temporary,*args],env=env,stderr=subprocess.DEVNULL)

            save('templates/result-details.json',{'reports':{}})
            save('scenarios/catalog.json',{'scenarios':{'process-terminate':{'title':{'en':'Process termination','zh-CN':'进程终止'}}}})
            source = {'cases':{'process-terminate':{'body':{'section':{'en':'English unchanged','zh-CN':'原文'}},'sourceSignature':'old-binding'}}}
            save('templates/discovery-pilot.json',source)
            for language in module.LOCALES:
                save('templates/translations/'+language+'.json',{'messages':{key:'Reviewed '+key for key in required}})
            git('init');git('add','templates','scenarios');git('commit','-m','Reviewed bilingual source',day='2020-01-03')
            source['cases']['process-terminate']['body']['section']['zh-CN']='仅中文更新'
            source['cases']['process-terminate']['sourceSignature']='new-binding'
            save('templates/discovery-pilot.json',source)
            git('add','templates/discovery-pilot.json');git('commit','-m','Chinese-only copy and binding',day='2020-01-04')
            for prefix in ('','zh-cn/',*PREFIXES.values()):
                target = snapshot/prefix/route/'index.html'
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(html.replace(SITE_URL+'/'+route,SITE_URL+'/'+prefix+route))
            manifest,_=module.prepare(root,snapshot)
            for prefix in ('',*PREFIXES.values()):
                self.assertEqual(manifest['pages'][prefix+route]['modified'],'2020-01-03',prefix)
            self.assertEqual(manifest['pages']['zh-cn/'+route]['modified'],'2020-01-04')

    def test_page_date_ignores_unrelated_changes_in_the_same_json_file(self):
        path = Path(__file__).resolve().parents[1] / 'scripts/prepare-editorial-dates.py'
        spec = importlib.util.spec_from_file_location('prepare_editorial_dates', path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)

            def git(*args, day=None):
                env = dict(os.environ, GIT_AUTHOR_NAME='Fixture', GIT_AUTHOR_EMAIL='fixture@example.test',
                           GIT_COMMITTER_NAME='Fixture', GIT_COMMITTER_EMAIL='fixture@example.test')
                if day:
                    env.update(GIT_AUTHOR_DATE=day+'T12:00:00+00:00', GIT_COMMITTER_DATE=day+'T12:00:00+00:00')
                return subprocess.check_output(['git','-C',temporary,*args],env=env,stderr=subprocess.DEVNULL)

            git('init')
            for day, data in [('2020-01-02',{'a':'old','b':'old'}),
                              ('2020-01-03',{'a':'reviewed','b':'old'}),
                              ('2020-01-04',{'a':'reviewed','b':'unrelated update'})]:
                (root/'copy.json').write_text(json.dumps(data))
                git('add','copy.json')
                git('commit','-m','Fixture editorial change',day=day)
            provenance = module.History(root).last_change('copy.json',lambda d:d['a'])
            self.assertEqual(provenance['date'],'2020-01-03')
            self.assertEqual(git('show',provenance['commit']+':copy.json').decode(),json.dumps({'a':'reviewed','b':'old'}))
            (root/'copy.json').write_text(json.dumps({'a':'uncommitted'}))
            with self.assertRaisesRegex(ValueError,'Commit editorial input'):
                module.History(root).last_change('copy.json',lambda d:d['a'])
