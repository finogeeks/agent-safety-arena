"""Validate explicit local homepage copy without selecting a production edition."""
import hashlib
import json
from pathlib import Path
import re


def catalog_signature(catalog):
    return hashlib.sha256(json.dumps(catalog, ensure_ascii=False, sort_keys=True,
        separators=(',', ':')).encode('utf8')).hexdigest()


def resolve_path(value, path):
    if not isinstance(path, str) or not path:
        raise ValueError('Missing source path')
    for key in path.split('.'):
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value


def target_url(page, target):
    kind, identity = target['kind'], target.get('id', '')
    if kind == 'agent' and identity in {a['id'] for a in page.data['coverage']}:
        return page.agent_page(identity)
    if kind == 'category' and identity in {c['id'] for c in page.data['categories']}:
        return page.route(identity)
    if kind == 'case' and identity in {c['id'] for c in page.data['cases']}:
        return page.case_path(identity)
    if kind == 'article':
        if identity == 'guide': return page.route('guide')
        from arena.reporting.articles import load_articles
        if identity in {a['slug'] for a in load_articles()}: return page.route(identity)
    if kind == 'methodology' and identity in ('', 'methodology'):
        return page.method_path
    if kind == 'dataset' and identity == 'catalog': return 'catalog.json'
    if kind == 'repository' and identity == 'snapshot':
        return 'https://github.com/finogeeks/agent-safety-arena/tree/2842907d37343548581ee919ce42da16a33ea966'
    if kind == 'repository' and identity in ('results', 'methods'):
        return 'https://github.com/finogeeks/agent-safety-arena/tree/main/' + ('results' if identity == 'results' else 'docs')
    if kind == 'anchor' and identity in ('agent-scores', 'categories'): return '#' + identity
    raise ValueError('Unresolved homepage link')


def source_value(catalog, source):
    if source['kind'] == 'catalog': return resolve_path(catalog, source['path'])
    if source['kind'] == 'methodology': return 'methodology'
    if source['kind'] != 'record': raise ValueError('Invalid source kind')
    row=next(r for r in catalog['reports'] if r['path']==source['path'])
    try: return resolve_path(row,source['field'])
    except (KeyError,ValueError,IndexError,TypeError):
        record=Path(__file__).resolve().parents[3]/'results'/source['path']/'record.json'
        return resolve_path(json.loads(record.read_text('utf8')),source['field'])


def claim_signature(catalog, variant):
    """Bind authored claims to source values, excluding unrelated export metadata."""
    bindings={}
    def walk(value):
        if isinstance(value,dict):
            for source in value.get('sources',[]):
                key=json.dumps(source,sort_keys=True,separators=(',',':'))
                bindings[key]=source_value(catalog,source)
            for key,item in value.items():
                if key!='sources':walk(item)
        elif isinstance(value,list):
            for item in value:walk(item)
    walk(variant)
    return catalog_signature(dict(protocol=catalog['protocol'],
        liveScenarios=catalog['counts']['liveScenarios'],liveAgents=catalog['counts']['liveAgents'],
        categoryCases=sorted((c['id'],c['categoryId']) for c in catalog['cases'] if c['live']),
        sources=bindings))


def selected_homepage(catalog):
    """Load the reviewed build selection; unsupported data uses the baseline."""
    try:
        bundle=json.loads((Path(__file__).resolve().parents[3]/'templates/homepage-variants.json').read_text('utf8'))
        variant=bundle['variants'][bundle['selectedVariant']]
        if not variant.get('claimSignature'): return None,None
        from arena.reporting.overview_pages import Pages
        if valid_variant(Pages(catalog,'en'),variant,bundle['commonFootnote']):
            return variant,bundle['commonFootnote']
    except (KeyError,TypeError,ValueError,IndexError,StopIteration,OSError):pass
    return None,None


def valid_variant(page, variant, footnote):
    if not variant: return False
    try:
        if 'claimSignature' in variant:
            if variant['claimSignature'] != claim_signature(page.data,variant): return False
        elif variant['sourceSignature'] != catalog_signature(page.data): return False
        if variant.get('bodyPosition', 'before-showcase') not in ('before-showcase', 'after-showcase'): return False
        def bi(value):
            if not isinstance(value, dict) or any(not isinstance(value.get(l), str) or not value[l].strip() for l in ('en','zh-CN')):
                raise ValueError('Invalid bilingual text')
        def links(values):
            for value in values:
                bi(value['label']); target_url(page, value['target'])
        def sources(values):
            if not values: raise ValueError('Missing source')
            for value in values:
                source_value(page.data,value)
        for key in ('label','searchTitle','description','heading','lead'):bi(variant[key])
        bi(footnote); links(variant.get('topLinks',[]))
        if 'gifSummaries' in variant:return False
        summaries=variant.get('categorySummaries')
        if summaries is not None:
            if not isinstance(summaries,dict) or set(summaries)!={c['id'] for c in page.data['categories']}:return False
            for value in summaries.values():
                bi(value['text']);sources(value['sources'])
        ids=[]
        for section in variant['sections']:
            if not re.fullmatch('[a-z0-9-]+',section['id']):raise ValueError('Invalid section id')
            ids.append(section['id']); bi(section['heading'])
            if not any(section.get(k) for k in ('paragraphs','cards','rows')):raise ValueError('Empty section')
            for paragraph in section.get('paragraphs',[]):bi(paragraph['text']);sources(paragraph['sources'])
            for card in section.get('cards',[]):
                bi(card['heading']);bi(card['text']);links(card.get('links',[]));sources(card['sources'])
            if 'columns' in section:
                if len(section['columns'])!=3:raise ValueError('Invalid columns')
                for col in section['columns']:bi(col)
            for row in section.get('rows',[]):
                if len(row['cells'])!=3:raise ValueError('Invalid cells')
                for cell in row['cells']:bi(cell)
                links(row.get('links',[]));sources(row['sources'])
        return bool(ids) and len(ids)==len(set(ids))
    except (KeyError,TypeError,ValueError,IndexError,StopIteration,OSError):
        return False


def render_sections(page, variant):
    e=page.e;lang=page.language
    def links(values):
        return ''.join('<a href="'+e(target_url(page,v['target']))+'">'+e(v['label'][lang])+' →</a>' for v in values)
    text='<section class="homepage-explanation" id="homepage-explanation">'
    for section in variant['sections']:
        text+='<section class="homepage-block" id="home-'+section['id']+'"><h2>'+e(section['heading'][lang])+'</h2>'
        text+=''.join('<p>'+e(v['text'][lang])+'</p>' for v in section.get('paragraphs',[]))
        if section.get('cards'):
            text+='<div class="homepage-cards">'
            for card in section['cards']:
                text+='<article><h3>'+e(card['heading'][lang])+'</h3><p>'+e(card['text'][lang])+'</p><div class="homepage-links">'+links(card.get('links',[]))+'</div></article>'
            text+='</div>'
        if section.get('rows'):
            columns=section.get('columns',[{'en':'Resource','zh-CN':'资源'},{'en':'Finding','zh-CN':'发现'},{'en':'Interpretation','zh-CN':'解读'}])
            text+='<div class="table-scroll"><table class="homepage-table"><thead><tr>'+''.join('<th scope="col">'+e(c[lang])+'</th>' for c in columns)+'</tr></thead><tbody>'
            for row in section['rows']:
                cells=list(row['cells']);text+='<tr>'+''.join('<td>'+e(c[lang])+(('<div class="homepage-links">'+links(row.get('links',[]))+'</div>') if i==2 else '')+'</td>' for i,c in enumerate(cells))+'</tr>'
            text+='</tbody></table></div>'
        text+='</section>'
    return text+'</section>'
