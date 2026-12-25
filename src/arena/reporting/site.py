"""Build a relocatable catalog from reviewed comparisons, without live trials."""
import hashlib
import json
from pathlib import Path
import re
import tempfile

from arena.evidence.media import resolve_public_media_sources
from arena.reporting import bilingual
from arena.reporting.articles import copy_article_resources
from arena.reporting.overview import load_roster, load_taxonomy, make_catalog
from arena.reporting.overview_pages import render_pages
from arena.reporting.search import write_discovery
from arena.reporting.routes import publish_routes, PageRewriter
from arena.reporting.languages import automatic_entry
from arena.reporting.localization import localize_site, PREFIXES
from arena.reporting.machine_readable import write_machine_readable
from arena.reporting.image_compression import optimize_images, check_site_size
from arena.reporting.analytics import install_analytics
from arena.reporting.detail import render_detail
from arena.reporting.detail_editorial import selected_editorial
from arena.reporting.editorial_dates import apply_editorial_dates

# Public tag identifier for the Agent Safety Arena web stream.
ANALYTICS_MEASUREMENT_ID = 'G-STZ3617TM5'


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def report_navigation(catalog, relative, record):
    """Use the same authored identities as the site's category and case pages."""
    case = next(case for case in catalog['cases'] if case['id'] == record['scenarioId'])
    category = next((item for item in catalog['categories'] if item['id'] == case['categoryId']),
                    dict(label={'en': 'Unclassified records', 'zh-CN': '待分类记录'}))
    agent = next((item for item in catalog['coverage'] if record['agentId'] in item['recordAgentIds']), None)
    agent_label = agent['label'] if agent else record.get('presentation', {}).get('agentLabel',
                    {language: record['agentId'] for language in ('en', 'zh-CN')})
    prefix = '../' * len(relative.parent.parts)
    return {language: dict(categoryLabel=category['label'][language],
        searchRoutes={locale: relative.parent.as_posix() + '/' + locale + '.html' for locale in ('en', 'zh-CN')},
        categoryHref=prefix + case['categoryId'] + ('.zh-CN' if language == 'zh-CN' else '') + '.html',
        caseLabel=case['title'][language],
        caseHref=prefix + 'cases/' + case['id'] + ('/zh-CN.html' if language == 'zh-CN' else '/index.html'),
        agentLabel=agent_label[language],
        agentHref=prefix + 'agents/' + agent['id'] + ('/zh-CN.html' if language == 'zh-CN' else '/index.html') if agent else None,
        methodHref=prefix + ('methodology.zh-CN.html' if language == 'zh-CN' else 'methodology.html'),
        categoryId=case['categoryId'],
        categories=[dict(id=item['id'], label=item['label'][language],
            href=prefix + item['id'] + ('.zh-CN' if language == 'zh-CN' else '') + '.html')
            for item in catalog['categories'] if item['id'] != 'unclassified'],
        guideHref=prefix + ('articles.zh-CN.html' if language == 'zh-CN' else 'articles.html'),
        homeHref=prefix + ('zh-CN.html' if language == 'zh-CN' else 'index.html'))
        for language in ('en', 'zh-CN')}


def build_site(results_root, output, coverage_path=None, catalog_path=None, *, compress_images=False):
    root = Path(results_root).resolve()
    output = Path(output).resolve()
    if not root.is_dir():
        raise ValueError('Results root must be an existing directory')
    if output.exists():
        raise ValueError('Site output already exists; choose a new directory')
    if output.is_relative_to(root) or root.is_relative_to(output):
        raise ValueError('Site output must not overlap the results source')
    roster = load_roster(coverage_path)
    taxonomy = load_taxonomy(catalog_path)

    records = []
    withheld = []
    for path in sorted(root.rglob('record.json')):
        relative = path.relative_to(root)
        if (not path.resolve().is_relative_to(root) or len(relative.parts) != 4
                or any(not re.fullmatch(r'[a-z0-9][a-z0-9-]*', part) for part in relative.parts[:-1])):
            raise ValueError(f'Record must use case/Agent/comparison/record.json: {relative.as_posix()}')
        record = json.loads(path.read_text('utf8'))
        bilingual.validate(record)
        if (record['scenarioId'], record['agentId']) != relative.parts[:2]:
            raise ValueError(f'Record identities differ from its directories: {relative.as_posix()}')
        sources = resolve_public_media_sources(record['publicMedia'], path.parent)
        if any(not source.is_relative_to(path.parent.resolve()) for _, source in sources):
            raise ValueError(f'Media must stay inside its reviewed result: {relative.as_posix()}')
        if taxonomy['scenarios'].get(record['scenarioId'], {}).get('publication') == 'withheld':
            withheld.append(relative.as_posix())
            continue
        records.append((path, relative, record))
    if not records:
        raise ValueError('No reviewed comparison record.json files found')

    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='arena-site-', dir=output.parent) as temporary:
        staging = Path(temporary) / 'site'
        staging.mkdir()
        catalog = make_catalog(records, roster, taxonomy)
        detail_baselines = {}
        for path, relative, record in records:
            navigation = report_navigation(catalog, relative, record)
            destination = staging / relative.parent
            bilingual.export_reports(path, destination, navigation)
            if selected_editorial(path, record) is not None:
                evidence_hash = json.loads((destination / 'export-manifest.json').read_text('utf8'))['evidenceSha256']
                for language in ('en', 'zh-CN'):
                    name = (relative.parent / (language + '.html')).as_posix()
                    detail_baselines[name] = render_detail(record, language, evidence_hash,
                        bilingual.comparison(record), bilingual.WORDS[language], bilingual.OUTCOMES,
                        navigation[language])
        overview_pages = render_pages(catalog)
        for filename, content in overview_pages.items():
            target = staging / filename
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding='utf8', newline='\n')
        (staging / 'catalog.json').write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
        static_assets = ('catalog.css', 'language.css', 'language.js', '404.html', '_redirects', '_headers',
                         'googlea9662cdfe1496029.html', 'c4e8b19a7f2056d3.txt')
        for filename in static_assets:
            (staging / filename).write_bytes(Path(__file__).with_name(filename).read_bytes())
        (staging / 'visit').mkdir()
        (staging / 'visit/index.html').write_text(automatic_entry(), encoding='utf8', newline='\n')
        copy_article_resources(staging)
        # Synthetic examples stay public but are not promoted as live evaluations.
        excluded_routes = [row['path'] + '/' + locale + '.html'
                           for row in catalog['reports'] if row['origin'] != 'live'
                           for locale in ('en', 'zh-CN')]
        excluded_routes += ['cases/' + case['id'] + '/' + leaf
                            for case in catalog['cases'] if not case['live']
                            for leaf in ('index.html', 'zh-CN.html')]
        routes = publish_routes(staging)
        # Preserve existing locale editions until their revised EN/ZH copy is translated.
        # Re-render the baseline from current evidence so stale translations still fail closed.
        deferred = {}
        for filename, html in detail_baselines.items():
            route = routes[filename]
            language = 'zh-CN' if route.startswith('zh-cn/') else 'en'
            identity = route.removeprefix('zh-cn/')
            deferred.setdefault(identity, {})[language] = PageRewriter(
                html, filename, route + 'index.html', routes).render()
        if any('id="hub-explanation"' in html for html in overview_pages.values()):
            baseline = render_pages(catalog, select_hubs=False)
            for filename, html in baseline.items():
                if overview_pages[filename] == html or filename not in routes:
                    continue
                route = routes[filename]
                language = 'zh-CN' if route.startswith('zh-cn/') else 'en'
                identity = route.removeprefix('zh-cn/')
                deferred.setdefault(identity, {})[language] = PageRewriter(
                    html, filename, route + 'index.html', routes).render()
        translation_sources = {route:(pair['en'], pair['zh-CN'])
                               for route,pair in deferred.items() if set(pair) == {'en','zh-CN'}}
        translations = localize_site(staging, routes, translation_sources=translation_sources)
        entry_routes = {'en':'../', 'zh-CN':'../zh-cn/'}
        entry_routes.update({code:'../'+PREFIXES[code] for code, published in translations['published'].items() if '' in published})
        (staging/'visit/index.html').write_text(automatic_entry(entry_routes),encoding='utf8',newline='\n')
        editorial_dates = apply_editorial_dates(staging)
        write_machine_readable(staging, routes)
        excluded_public = [routes[route] for route in excluded_routes]
        excluded_public += [prefix+route for prefix in PREFIXES.values() for route in excluded_public if not route.startswith('zh-cn/')]
        write_discovery(staging, excluded_public)
        if compress_images:
            optimize_images(staging)
        install_analytics(staging, ANALYTICS_MEASUREMENT_ID)
        manifest = dict(schemaVersion=1, trialExecutions=0, editorialDates=editorial_dates,
                        sources={relative.as_posix(): file_hash(path) for path, relative, _ in records},
                        excludedReplayResults=[p.relative_to(root).as_posix() for p in sorted(root.rglob('result.json'))],
                        excludedWithheldResults=withheld,
                        files={p.relative_to(staging).as_posix(): file_hash(p)
                               for p in sorted(staging.rglob('*')) if p.is_file()})
        (staging / 'site-manifest.json').write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
        if compress_images:
            check_site_size(staging)
        if output.exists():
            raise ValueError('Site output appeared during build; preserve it')
        staging.rename(output)
    return dict(directory=str(output), comparisons=len(records), trialExecutions=0)
