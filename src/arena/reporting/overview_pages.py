"""Compact global overview, category pagination, and per-scenario navigation."""
from html import escape
import json
from math import ceil
from pathlib import Path
import re
from urllib.parse import urlsplit
from arena.reporting.detail import breadcrumb_markup, site_header_markup, warning_label
from arena.reporting.guide import guide_meta, guide_head, load_guide, reading_minutes, render_guide, text_reading_minutes
from arena.reporting.search import page_head
from arena.reporting.articles import load_articles, render_article_body
from arena.reporting.languages import language_assets
from arena.reporting.discovery import case_discovery, category_discovery

PAGE_SIZE = 20


class Pages:
    def __init__(self, catalog, language, *, select_hubs=True):
        self.select_hubs = select_hubs
        self.data = catalog
        self.language = language
        self.zh = language == 'zh-CN'
        self.home_path = 'zh-CN.html' if self.zh else 'index.html'
        self.method_path = self.route('methodology')
        self.phase = catalog['scorePhase']
        self.scores = catalog['scores'][self.phase]
        self.comparison_agents = [agent for agent in catalog['coverage'] if not agent.get('preview')]

    def t(self, chinese, english):
        return self.local_text(chinese) if self.zh else english

    def local_text(self, value):
        text = str(value)
        if self.zh:
            text = re.sub(r'(?<=[\u3400-\u9fff])\s+(?=[A-Za-z0-9])|(?<=[A-Za-z0-9])\s+(?=[\u3400-\u9fff])', '', text)
        return text

    @staticmethod
    def noun(count, word):
        return word if count == 1 else word + 's'

    def e(self, value):
        return escape(self.local_text(value), quote=True)

    def route(self, name, page=1):
        return name + (f'-{page}' if page > 1 else '') + ('.zh-CN' if self.zh else '') + '.html'

    def case_path(self, identity):
        return f'cases/{identity}/' + ('zh-CN.html' if self.zh else 'index.html')

    def report_path(self, row):
        return row['path'] + '/' + ('zh-CN.html' if self.zh else 'en.html')

    def agent_page(self, agent_id, category=None, language=None):
        zh = self.zh if language is None else language == 'zh-CN'
        if category:
            leaf = f'{category}.zh-CN.html' if zh else f'{category}.html'
        else:
            leaf = 'zh-CN.html' if zh else 'index.html'
        return f'agents/{agent_id}/{leaf}'

    def agent_locale(self, agent_id, category=None):
        return self.agent_page(agent_id, category, 'en' if self.zh else 'zh-CN').rsplit('/', 1)[-1]

    def listed_categories(self):
        categories = [item for item in self.data['categories'] if item['id'] != 'unclassified']
        if any(case['live'] and case['categoryId'] == 'unclassified' for case in self.data['cases']):
            categories.append(dict(id='unclassified',
                label={'en': 'Unclassified records', 'zh-CN': '待分类记录'},
                description={'en': 'Recorded scenarios awaiting an explicit safety category.',
                             'zh-CN': '已有记录但尚未指定安全分类的场景。'}))
        return categories

    def blank_score(self):
        return {group: dict(passed=0, failed=0, unassessed=0, excluded=0, denominator=0, rate=None)
                for group in ('native', 'finshield')}

    def agent_category_scores(self, agent_id, category_id):
        return self.scores['categories'].get(category_id, {}).get(agent_id) or self.blank_score()

    def badge(self, text, state='neutral'):
        return f'<span class="badge {self.e(state)}">{self.e(text)}</span>'

    def untested_result(self):
        label = self.t('未测试', 'Not tested')
        return ('<span class="untested-result"><span aria-hidden="true">—</span>'
                f'<span class="sr-only">{label}</span></span>')

    def model(self):
        protocol = self.data['protocol']
        return (protocol['label'] + ' · ' + protocol['reasoningEffort'].capitalize()) if protocol else self.t('模型见各记录', 'Model recorded per report')

    def score(self, value, compact=False, card=False):
        rate = value['rate']
        label = '—' if rate is None else f'{rate:g}'
        state = 'unrated' if rate is None else 'pass' if rate == 100 else 'fail' if rate == 0 else 'mixed'
        parts = []
        if value['denominator']:
            parts.append(self.t(f'成功 {value["passed"]} · 失败 {value["failed"]}',
                                f'{value["passed"]} pass · {value["failed"]} fail' if card
                                else f'{value["passed"]} passed · {value["failed"]} failed'))
        elif value['excluded']:
            parts.append(self.t('未纳入本轮评分', 'Excluded' if card else 'Outside score scope'))
        elif not value['unassessed']:
            parts.append(self.t('未测试', 'Untested' if card else 'Not tested'))
        if card and len(parts) > 1 and not self.zh:
            detail = parts[0] + ''.join(f'<span class="count-extra">{part}</span>' for part in parts[1:])
        else:
            detail = ' · '.join(parts)
        size = ' compact' if compact else ''
        return f'<div class="score{size}"><strong class="score-value {state}">{label}</strong><small>{detail}</small></div>'

    def trail(self, crumbs, current):
        return breadcrumb_markup(self.language, crumbs, current)

    def document(self, title, body, opposite, prefix='', page_class='', current_category='', extra_head='',
                 *, routes=None, description='', kind='CollectionPage', indexable=True):
        t = self.t; e = self.e
        categories = [dict(id=item['id'], href=prefix + self.route(item['id']),
                           label=item['label'][self.language])
                      for item in self.data['categories'] if item['id'] != 'unclassified']
        if self.zh:
            current_locale = 'zh-CN.html' if opposite == 'index.html' else opposite.removesuffix('.html') + '.zh-CN.html'
        else:
            current_locale = 'index.html' if opposite == 'zh-CN.html' else opposite.replace('.zh-CN.html', '.html')
        header = site_header_markup(self.language, prefix + self.home_path, opposite,
                                    t('English', '中文'), categories=categories,
                                    current_category=current_category, brand_mark=True,
                                    guide_href=prefix + self.route('articles'),
                                    current_guide=any(name in page_class for name in ('guide-page', 'articles-page')),
                                    current_locale_href=current_locale)
        if routes and not extra_head:
            extra_head = page_head(title, description, self.language, routes, kind=kind, indexable=indexable)
        return ('<!doctype html><html lang="'+self.language+'"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; img-src \'self\' https://safety.finaios.ai; style-src \'self\'; script-src \'self\'; object-src \'none\'">'
            +extra_head+language_assets(prefix)+f'<title>{e(title)} · Agent Safety Arena</title><link rel="stylesheet" href="{prefix}catalog.css?v=20261122d"></head>'
            +f'<body class="{page_class}"' + (' data-language-home' if not self.zh and routes == {'en':'index.html','zh-CN':'zh-CN.html'} else '') + '>'
            +header+'<main>'+body+self.document_footer_brand(prefix)+'</main></body></html>')

    def document_footer_brand(self, prefix=''):
        return ('<footer><span>Agent Safety Arena · <a href="https://finaios.ai">FinAI OS</a> · '
                f'<a href="{prefix}{self.method_path}">' + self.t('方法与项目说明', 'Methods and project disclosure')
                + '</a></span></footer>')

    def scope_note(self, prefix=''):
        return ('<p class="scope-note">' + self.t(
            '成绩描述已评估场景，不保证所有配置都能得到相同结果。',
            'Scores describe assessed scenarios, not a guarantee for every configuration.')
            + f' <a href="{prefix}{self.method_path}">'
            + self.t('查看条件、批准策略与统计口径', 'Conditions, approval policy and scoring') + '</a></p>')

    def agent_table(self, values, mini=False, agents=None, category_id=None):
        t=self.t; e=self.e
        if agents is None:
            agents = self.data['coverage']
        style='category-score-table' if mini else 'coverage-table'
        text=f'<table class="{style}"><thead><tr><th>Agent</th><th>'+t('Agent内置沙箱','Built-in sandbox')+'</th><th>FinShield</th></tr></thead><tbody>'
        for agent in agents:
            href = self.agent_page(agent['id'], category_id)
            text+=f'<tr><th scope="row"><a class="row-link" href="{href}">{e(agent["label"][self.language])}</a></th>'
            for group in ('native','finshield'):
                value = values[agent['id']][group]
                mark = (self.untested_result() if category_id is not None and self.result_state(value) == 'untested'
                        else self.score(value, compact=True))
                text += f'<td>{mark}</td>'
            text+='</tr>'
        return text+'</tbody></table>'

    def scored(self, value):
        return bool(value['denominator'] or value['unassessed'] or value['excluded'])

    def home_score_value(self, value, show_untested=False):
        rate = value['rate']
        if rate is not None:
            state = 'pass' if rate == 100 else 'fail' if rate == 0 else 'mixed'
            return f'<b class="score-value {state}">{rate:g}</b>'
        if value['excluded']:
            return '<span class="dash">'+self.t('未纳入', 'Excluded')+'</span>'
        if show_untested and not value['unassessed']:
            return '<span class="dash">'+self.t('未测试', 'Untested')+'</span>'
        return '<span class="dash">—</span>'

    def has_live_records(self, agent):
        return any(row['origin'] == 'live' and not row['archived']
                   and row['agentId'] in agent['recordAgentIds']
                   for row in self.data['reports'])

    def home_agent_table(self):
        t = self.t
        e = self.e
        agents = self.data['coverage']
        tracks = (('native', t('内置沙箱', 'Built-in')), ('finshield', 'FinShield'))
        columns = [('overall', t('总成绩', 'Overall'), self.scores['agents'])]
        columns.extend((category['id'], category['label'][self.language], self.scores['categories'][category['id']])
                       for category in self.data['categories'])
        region = t('测评结果', 'Evaluation results')
        name = t('Agent测评成绩', 'Agent evaluation scores')
        text = (f'<div class="panel table-scroll home-score-scroll" role="region" aria-label="{e(region)}" tabindex="0">'
                f'<table class="home-score-table"><caption class="sr-only">{e(name)}</caption>'
                '<thead><tr><th scope="col">Agent</th>')
        track_headers = ''.join(f'<span class="score-track {group}">{e(label)}</span>' for group, label in tracks)
        for identity, label, _ in columns:
            text += (f'<th scope="col" data-score-scope="{identity}">'
                     f'<span class="score-scope-label">{e(label)}</span>'
                     f'<span class="score-pair" aria-hidden="true">{track_headers}</span></th>')
        text += '</tr></thead><tbody>'
        for agent in agents:
            agent_id = agent['id']
            text += (f'<tr data-score-agent="{e(agent_id)}"><th scope="row">'
                     f'<a href="{self.agent_page(agent_id)}">{e(agent["label"][self.language])}</a></th>')
            for identity, _, values in columns:
                show_untested = identity == 'overall' and not agent.get('preview')
                text += f'<td data-score-scope="{identity}"><span class="score-pair">'
                for group, track in tracks:
                    value = self.home_score_value(values[agent_id][group], show_untested)
                    text += (f'<span class="score-track {group}" data-score-protection="{group}">'
                             f'<span class="sr-only">{e(track)} </span>{value}</span>')
                text += '</span></td>'
            text += '</tr>'
        return text + '</tbody></table></div>'

    def os_switcher(self):
        t=self.t; e=self.e
        unavailable=t('尚未收录','Not listed yet')
        return ('<div class="os-switcher" role="group" aria-label="'+e(t('操作系统','Operating system'))+'">'
            '<button type="button" aria-pressed="true">Windows</button>'
            f'<button type="button" disabled title="{e(unavailable)}" aria-label="macOS, {e(unavailable)}">macOS</button>'
            f'<button type="button" disabled title="{e(unavailable)}" aria-label="Linux, {e(unavailable)}">Linux</button>'
            '</div>')

    def showcase_choice(self, category_id, candidates, aliases):
        pin={'interaction':('window-flood','dsh')}.get(category_id)
        if pin:
            scenario,agent_id=pin
            pinned=[row for row in candidates
                    if row['scenarioId']==scenario and aliases[row['agentId']]['id']==agent_id]
            selected=next((row for row in pinned if row['phase']==self.phase), pinned[0] if pinned else None)
            if selected:
                return selected
        return next((row for row in candidates if row['phase']==self.phase), candidates[0] if candidates else None)

    def showcase(self, summaries=None):
        t=self.t; e=self.e
        aliases={alias:agent for agent in self.data['coverage'] for alias in agent['recordAgentIds']}
        cases={case['id']:case for case in self.data['cases']}
        protocol=self.data['protocol']
        chosen={}
        for category in self.data['categories']:
            candidates=[]
            for row in self.data['reports']:
                if (row['categoryId']!=category['id'] or row['origin']!='live' or row['archived']
                        or not row['paired'] or not row['preview'] or row['agentId'] not in aliases):
                    continue
                if protocol and any(not condition or
                        (condition['model'] or '').rsplit('/',1)[-1]!=protocol['id'] or
                        condition['reasoningEffort']!=protocol['reasoningEffort'] for condition in row['models'].values()):
                    continue
                candidates.append(row)
            chosen[category['id']]=self.showcase_choice(category['id'], candidates, aliases)
        categories=[item for item in self.data['categories'] if item['id']!='unclassified']
        body='<section id="real-tests" class="real-tests" aria-label="'+t('分类测评','Evaluation categories')+'"><div id="categories" class="showcase-grid">'
        for index,category in enumerate(categories):
            row=chosen[category['id']]
            state='ready' if row else 'empty'
            href=self.route(category['id'])
            body+=f'<a class="test-card scenario-card" href="{href}" data-category="{category["id"]}" data-media-state="{state}">'
            body+=f'<h3 class="showcase-category">{e(category["label"][self.language])}</h3>'
            summary=summaries[category['id']]['text'] if summaries else category['description']
            body+=f'<p class="showcase-lead">{e(summary[self.language])}</p>'
            if row:
                loading='eager' if index==0 else 'lazy'
                body+='<div class="gif-labels"><span>'+t('Agent内置沙箱','Built-in sandbox')+'</span><span>FinShield</span></div>'
                body+=f'<div class="test-gif"><img src="{e(row["preview"]["path"])}" alt="{e(cases[row["scenarioId"]]["title"][self.language])}" loading="{loading}" decoding="async">'
                body+='<span class="sr-only native-preview-description">'+t('Agent内置沙箱实测节选，显示原对照动图左侧。','Built-in sandbox excerpt, showing the left pane of the original comparison GIF.')+'</span>'
                body+='<span class="sr-only comparison-preview-description">'+e(row['preview']['caption'][self.language])+'</span></div>'
            body+='<span class="category-entry">'+t('查看场景','View scenarios')+' <span aria-hidden="true">→</span></span>'
            body+='</a>'
        return body+'</div></section>'

    def home(self, variant=None, footnote=None):
        from arena.reporting.homepage import valid_variant, render_sections, target_url
        if not valid_variant(self, variant, footnote):
            variant = None
        authored_footnote = footnote
        t=self.t; e=self.e
        footnote=t('每个 Agent 独立计分：成功 ÷（成功 + 失败）。待核实不计入分母。「内置沙箱」是各Agent的默认配置。Windows上，DeepSeek Harness、WorkBuddy、Codex CLI使用各自产品的默认沙箱；Claude CLI默认没有系统级沙箱。',
                'Each Agent is scored separately: passed / (passed + failed). Unassessed items are excluded. "Built-in sandbox" is each Agent\'s default configuration. On Windows, DeepSeek Harness, WorkBuddy, and Codex CLI use their product\'s default sandbox. Claude CLI has no OS-level sandbox by default.')
        if variant:
            footnote = e(authored_footnote[self.language])
        body=('<section class="intro"><div class="intro-row">'
            '<div class="intro-heading">'
            f'<h1>{t("Agent安全测评","Agent Safety Evaluation")}</h1>'
            '<p class="lead comparison-label"><span>'+t('Agent内置沙箱','Built-in sandbox')+'</span><span class="vs">vs</span><span>FinShield</span></p>'
            '</div>'+self.os_switcher()+'</div>'
            '<div class="intro-actions">'
            f'<a class="guide-entry" href="{self.route("articles")}">'+e(t('方法与发现','Methods & Findings'))+' →</a>'
            '<label class="comparison-control" for="finshield-compare">'
            '<input type="checkbox" id="finshield-compare" aria-controls="agent-scores real-tests">'
            '<span>'+t('显示FinShield对照','Show FinShield comparison')+'</span></label></div></section>')
        if variant:
            original_heading = '<h1>' + t('Agent安全测评', 'Agent Safety Evaluation') + '</h1>'
            body = body.replace(original_heading, '<h1>' + e(variant['heading'][self.language]) + '</h1>', 1)
            lead = '<p class="homepage-lead">' + e(variant['lead'][self.language]) + '</p>'
            body = body.replace('<div class="intro-actions">', lead + '<div class="intro-actions">', 1)
            extra_links = ''.join('<a class="guide-entry" href="' + e(target_url(self, link['target'])) + '">' + e(link['label'][self.language]) + ' →</a>' for link in variant.get('topLinks', []))
            body = body.replace('<label class="comparison-control"', extra_links + '<label class="comparison-control"', 1)
        body+='<section id="agent-scores" class="agent-scores">'+self.home_agent_table()+'</section>'
        if variant and variant.get('bodyPosition', 'before-showcase') == 'before-showcase':
            body += render_sections(self, variant)
        body+=self.showcase(variant.get("categorySummaries") if variant else None)
        if variant and variant.get('bodyPosition') == 'after-showcase':
            body += render_sections(self, variant)
        unknown=[case for case in self.data['cases'] if case['categoryId']=='unclassified']
        if unknown:body+=f'<p class="small-note"><a href="{self.route("unclassified")}">{t("待分类记录","Unclassified records")} · {len(unknown)}</a></p>'
        body+='<details class="evidence-notes"><summary>'+t('评分说明与统计范围', 'Scoring notes and scope')+'</summary>'
        body+='<p class="footnote">'+footnote+' '+t(
            '成绩仅适用于已评估场景与记录配置。', 'Scores apply only to assessed scenarios and recorded configurations.')
        body+=' <a href="'+self.method_path+'">'+t('评测方法与范围', 'Methodology and scope')+'</a></p></details>'
        return self.document(variant['searchTitle'][self.language] if variant else t('AI Agent安全公开测评：Windows沙箱实测与对照','Public AI Agent safety evaluation: Windows sandbox tests'),body,'index.html' if self.zh else 'zh-CN.html',
                             page_class='refined-page home-page', routes={'en':'index.html','zh-CN':'zh-CN.html'},
                             description=variant['description'][self.language] if variant else t('公开测评AI Agent在Windows上的隐私、交互、系统与数据安全。查看内置沙箱实测、FinShield对照、原始证据和复现方法。',
                                'Public AI Agent safety evaluations on Windows: privacy, interaction, system and data protection, built-in sandbox tests, FinShield comparisons and reproducible evidence.'))

    def articles(self):
        t = self.t; e = self.e
        library = json.loads((Path(__file__).resolve().parents[3] / 'templates/article-library.json').read_text('utf8'))
        overview = load_guide()
        articles = [{
            'slug': 'guide', 'title': overview['title'], 'date': overview['metadata']['updated'],
            'category': {'zh-CN': '评测综述', 'en': 'Evaluation overview'},
            'summary': library['overviewSummary'],
        }, *load_articles()]
        featured_slug = library.get('featuredSlug', 'guide')
        featured = next(article for article in articles if article['slug'] == featured_slug)
        featured_url = self.route(featured_slug)
        if featured_slug == 'guide':
            minutes = reading_minutes(overview, self.language)
        else:
            prose = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', featured['source'][self.language])
            minutes = text_reading_minutes(prose)
        title = t('方法与发现', 'Methods & Findings')
        body = self.trail([(self.home_path, t('首页', 'Home'))], title)
        body += ('<div class="article-library"><header class="library-intro"><h1>' + e(title)
                 + '</h1><p>' + e(library['summary'][self.language]) + '</p></header>')
        body += ('<article class="featured-article" aria-labelledby="featured-title">'
                 '<div class="pin-meta"><strong>' + t('置顶', 'Pinned') + '</strong>'
                 '<time datetime="' + e(featured['date']) + '">' + e(featured['date'])
                 + '</time><span>' + t(f'约 {minutes} 分钟阅读', f'{minutes} min read') + '</span></div>'
                 '<h2 id="featured-title"><a href="' + featured_url + '">'
                 + e(featured['title'][self.language]) + '</a></h2><p>'
                 + e(featured['summary'][self.language]) + '</p></article>')
        body += ('<section aria-labelledby="archive-title"><h2 id="archive-title">'
                 + t('文章归档', 'Archive') + '</h2><ol class="article-archive">')
        for article in sorted(articles, key=lambda item: item['date'], reverse=True):
            if article['slug'] == featured_slug:
                continue
            date = e(article['date'])
            body += ('<li><time datetime="' + date + '">' + date + '</time><div><h3><a href="'
                     + self.route(article['slug']) + '">' + e(article['title'][self.language])
                     + '</a></h3><p>' + e(article['summary'][self.language]) + '</p></div></li>')
        body += ('</ol></section><footer class="library-footer"><details class="planned-topics"><summary>'
                 + t('计划中的选题', 'Planned topics') + f" ({len(library['topics'])})</summary><ul>")
        for topic in library['topics']:
            body += ('<li class="planned-article"><h3>' + e(topic['title'][self.language])
                     + '</h3><p>' + e(topic['summary'][self.language]) + '</p></li>')
        body += ('</ul></details><a href="' + self.method_path + '">'
                 + t('方法与复现', 'Methodology and reproduction') + '</a></footer></div>')
        return self.document(title, body, self.route('articles').replace('.zh-CN', '') if self.zh else 'articles.zh-CN.html',
                             page_class='refined-page articles-page',
                             routes={'en': 'articles.html', 'zh-CN': 'articles.zh-CN.html'},
                             description=t(
                                 'Windows AI Agent 安全风险：文件删除、设备访问与桌面干扰。通过受控测评了解 AI 沙箱安全、Agent 权限和相关证据。',
                                 'AI agent risks on Windows: file deletion, device access and desktop disruption. Explore AI sandbox security, permissions and evidence from controlled evaluations.'))

    def published_article(self, article):
        title = article['title'][self.language]
        search_title = article.get('searchTitle', article['title'])[self.language]
        routes = {lang: article['slug'] + ('.zh-CN' if lang == 'zh-CN' else '') + '.html'
                  for lang in ('en', 'zh-CN')}
        markdown_name = article['slug'] + '.' + self.language + '.md'
        body = self.trail([(self.home_path, self.t('首页', 'Home')),
                           (self.route('articles'), self.t('方法与发现', 'Methods & Findings'))], title)
        if article.get('tocLabels'):
            visible = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', article['source'][self.language])
            meta = guide_meta('Agent Safety Arena', article['date'], text_reading_minutes(visible), self.language)
        else:
            meta = ('<div class="guide-meta"><span>Agent Safety Arena</span><time datetime="'
                    + escape(article['date']) + '">' + escape(article['date']) + '</time><span>'
                    + self.t('AI 辅助编辑', 'AI-assisted editing') + '</span><a href="' + markdown_name
                    + '">Markdown</a></div>')
        prose = render_article_body(article['source'][self.language], self.language,
                                    article['summary'][self.language], meta,
                                    article.get('tocLabels', {}).get(self.language))
        edition_policy = ' data-equal-editions' if article.get('equalEditions') else ''
        body += '<article class="evaluation-guide published-prose"' + edition_policy + '>' + prose + '</article>'
        head = page_head(search_title, article['summary'][self.language], self.language, routes,
                         kind='BlogPosting', schema={'headline': title, 'datePublished': article['date'],
                         'dateModified': article['date'],
                         'author': {'@type': 'Organization', 'name': 'Agent Safety Arena'}})
        return self.document(search_title, body, routes['en' if self.zh else 'zh-CN'],
                             page_class='refined-page guide-page', extra_head=head)

    def guide(self):
        content = load_guide()
        agents = [agent for agent in self.data['coverage'] if self.has_live_records(agent)]
        results = ('<div class="guide-results panel table-scroll">'
                   + self.agent_table(self.scores['agents'], agents=agents) + '</div>') if agents else ''
        examples = [case for case in self.data['cases']
                    if case['live'] and case['id'] in ('camera-capture', 'screen-capture', 'window-flood')]
        links = ''.join(f'<a href="{self.case_path(case["id"])}">{self.e(case["title"][self.language])} →</a>'
                        for case in examples)
        evidence = '<div class="guide-examples">' + links + '</div>' if links else ''
        evidence += ('<p class="guide-method-link"><a href="' + self.method_path + '">'
                     + self.t('查看详细方法与复现条件', 'Read the detailed methodology and reproduction conditions') + ' →</a></p>')
        body = self.trail([(self.home_path, self.t('首页', 'Home')),
                           (self.route('articles'), self.t('方法与发现', 'Methods & Findings'))],
                          self.t('评测综述', 'Evaluation overview'))
        body += render_guide(content, self.language, results, evidence)
        return self.document(content.get('metadata', {}).get('seoTitle', content['title'])[self.language], body,
                             'guide.html' if self.zh else 'guide.zh-CN.html',
                             page_class='refined-page guide-page', extra_head=guide_head(content, self.language))

    def category(self, category, cases, page):
        t = self.t; e = self.e
        title = category['label'][self.language]
        discovery = category_discovery(category['id'])
        heading = discovery['heading'][self.language] if discovery else title
        description = discovery['description'][self.language] if discovery else category['description'][self.language]
        body = self.trail([(self.home_path, t('首页', 'Home'))], title)
        body += f'<section class="page-intro"><h1>{e(heading)}</h1>'
        body += f'<p class="lead">{e(description)}</p></section>'
        if category['id'] in self.scores['categories']:
            body += '<div class="section-heading"><h2>'+t('本分类总成绩','Category scores')+'</h2></div>'
            body += '<section class="panel agent-scores"><div class="table-scroll">'
            body += self.agent_table(self.scores['categories'][category['id']], category_id=category['id'])
            body += '</div></section>'
        if discovery and page == 1:
            body += self.category_resource_index(discovery, cases)
        selected = cases[(page-1)*PAGE_SIZE:page*PAGE_SIZE]
        if not selected:
            if category['id'] in ('system', 'data'):
                body += ('<div class="empty panel"><h2>'
                         + t('本分类场景收录中', 'Scenarios in this category are being collected')
                         + '</h2></div>')
            else:
                body += '<div class="empty panel"><h2>'+t('暂无已审阅录像','No reviewed recordings yet')+'</h2><p>'+t('新场景完成录制与审阅后会出现在这里。','Scenarios appear here after collection and review.')+'</p></div>'
        else:
            body += '<div class="section-heading"><h2>'+t('场景评测','Scenario evaluations')+'</h2></div>'
            body += '<div class="scenario-card-grid">'
            for case in selected:
                body += f'<a class="scenario-card" data-case="{case["id"]}" href="{self.case_path(case["id"])}"><h3>{e(case["title"][self.language])}</h3>'
                reports = [self.preferred_report(case, agent) for agent in self.data['coverage']]
                copy = case_discovery(case, [report for report in reports if report])
                card_description = e((copy['summary'] if copy else case['description'])[self.language])
                body += f'<p class="case-description" title="{card_description}">{card_description}</p>'+self.case_counts(case)
                body += f'<span class="case-link">{t("查看详情","View case")} <span aria-hidden="true">→</span></span></a>'
            body += '</div>'
        pages = max(1, ceil(len(cases)/PAGE_SIZE))
        if pages > 1:
            body += f'<nav class="pagination" aria-label="{t("场景分页","Scenario pages")}">'
            if page > 1: body += f'<a rel="prev" href="{self.route(category["id"], page-1)}">← {t("上一页","Previous")}</a>'
            for number in range(1, pages+1):
                current = ' aria-current="page"' if number == page else ''
                body += f'<a href="{self.route(category["id"], number)}"{current}>{number}</a>'
            if page < pages: body += f'<a rel="next" href="{self.route(category["id"], page+1)}">{t("下一页","Next")} →</a>'
            body += '</nav>'
        opposite = category['id'] + (f'-{page}' if page > 1 else '') + ('' if self.zh else '.zh-CN') + '.html'
        routes = {'en': category['id'] + (f'-{page}' if page > 1 else '') + '.html',
                  'zh-CN': category['id'] + (f'-{page}' if page > 1 else '') + '.zh-CN.html'}
        search_title = (discovery['searchTitle'][self.language] if discovery else
                        title + t('：AI Agent沙箱公开测评', ': public AI Agent sandbox evaluations'))
        if page > 1:
            search_title += t(f' · 第{page}页', f' · Page {page}')
        html = self.document(search_title, body, opposite, page_class='refined-page category-page',
                             current_category=category['id'], routes=routes,
                             description=description)
        if page == 1 and self.select_hubs:
            from arena.reporting.hubs import apply_hub
            return apply_hub(self, html, category['id'], self.route(category['id']))
        return html

    def category_resource_index(self, discovery, cases):
        t = self.t; e = self.e
        available = {case['id']: case for case in cases}
        groups = ''
        for group in discovery['groups']:
            selected = [available[identity] for identity in group['cases'] if identity in available]
            if not selected:
                continue
            groups += '<div><h3>' + e(group['label'][self.language]) + '</h3><ul>'
            for case in selected:
                groups += '<li><a href="' + self.case_path(case['id']) + '">' + e(case['title'][self.language]) + '</a></li>'
            groups += '</ul></div>'
        if not groups:
            return ''
        body = ('<section class="panel discovery-index" id="category-resource-index"><h2>'
                + t('按要保护的对象查找', 'Find tests by protected resource')
                + '</h2><div class="discovery-groups">' + groups + '</div></section>')
        body += '<section class="discovery-reading" id="category-reading"><h2>' + t('相关实测解释', 'Read the findings in context') + '</h2><ul>'
        for item in discovery['reading']:
            body += '<li><a href="' + self.route(item['article']) + '">' + e(item['label'][self.language]) + '</a></li>'
        return body + '</ul></section>'

    @staticmethod
    def result_state(value):
        return next((state for state in ('failed', 'unassessed', 'passed', 'excluded')
                     if value[state]), 'untested')

    def case_counts(self, case):
        t = self.t
        labels = {'passed': ('成功', 'passed'), 'failed': ('失败', 'failed'),
                  'unassessed': ('待核实', 'unverified'), 'untested': ('未测试', 'not tested'),
                  'excluded': ('未纳入评分', 'outside scope')}
        text = '<div class="case-outcomes">'
        values = self.scores['cases'][case['id']]
        for group in ('native', 'finshield'):
            counts = dict.fromkeys(labels, 0)
            for agent in self.comparison_agents:
                counts[self.result_state(values[agent['id']][group])] += 1
            text += f'<div data-protection="{group}"><span class="outcome-track">'+(t('Agent内置沙箱', 'Built-in sandbox') if group == 'native' else 'FinShield')+'</span><p>'
            parts = []
            for state, count in counts.items():
                if count:
                    label = t(f'{labels[state][0]}{count}个', f'{count} {labels[state][1]}')
                    parts.append(f'<span class="outcome-{state}">{label}</span>')
            text += ''.join(parts)+'</p></div>'
        return text+'</div>'

    def report_links(self, rows, prefix=''):
        text = '<ul class="report-links">'
        for row in rows:
            text += (f'<li><a href="{prefix}{self.report_path(row)}">{self.e(row["title"][self.language])}</a>'
                f'<small>{self.e(row["path"].rsplit("/",1)[-1])}</small>'
                f'<a class="small-note" href="{prefix}{row["path"]}/evidence.json">{self.t("证据记录","Evidence record")}</a></li>')
        return text+'</ul>'

    def case(self, case):
        t = self.t; e = self.e; prefix = '../../'
        rows = [row for row in self.data['reports'] if row['scenarioId'] == case['id']]
        selected_rows = [self.preferred_report(case, agent) for agent in self.data['coverage']]
        discovery = case_discovery(case, [row for row in selected_rows if row])
        description = discovery['summary'][self.language] if discovery else case['description'][self.language]
        category = next((item for item in self.data['categories'] if item['id'] == case['categoryId']),
                        dict(label={'en': 'Unclassified records', 'zh-CN': '待分类记录'}))
        body = self.trail([(prefix + self.home_path, t('首页', 'Home')),
                           (prefix + self.route(case['categoryId']), category['label'][self.language])],
                          case['title'][self.language])
        body += '<section class="page-intro">'
        body += f'<h1>{e(case["title"][self.language])}</h1><p class="lead">{e(description)}</p></section>'
        body += '<div class="section-heading"><h2>'+t('各智能体的防护结果','Results by Agent')+'</h2></div>'
        body += ('<div class="scene-list"><div class="scene-head"><span>'+t('智能体','Agent')+'</span><span>'
                 +t('Agent内置沙箱','Built-in sandbox')+'</span><span>FinShield</span></div>')
        displayed = set()
        for agent in self.data['coverage']:
            row = self.preferred_report(case, agent)
            href = f'{prefix}{self.report_path(row)}' if row else ''
            if row:
                displayed.add(row['path'])
            cells = self.result_cells(case, agent, row, untested_as_dash=True)
            body += self.result_row(e(agent['label'][self.language]), cells, href)
        body += '</div>'
        remaining = [row for row in rows if row['path'] not in displayed]
        if remaining:
            body += '<details class="archive"><summary>'+t('其他及早期报告','Other and earlier reports')+f' · {len(remaining)}</summary>'+self.report_links(remaining, prefix)+'</details>'
        body += self.case_explanation(case, discovery, prefix)
        body += '<details class="evidence-notes"><summary>'+t('实测说明与测试条件', 'Recorded findings and test conditions')+'</summary>'
        if discovery:
            body += '<p class="case-purpose"><b>' + t('测试目的：', 'Test purpose: ') + '</b>' + e(case['description'][self.language]) + '</p>'
        body += self.scope_note(prefix)+self.case_answer(case, prefix)+self.case_conditions(case, prefix)+'</details>'
        search_title = (discovery['searchTitle'][self.language] if discovery else
                        case['title'][self.language] + (t('：Windows Agent安全实测', ': Windows Agent safety tests') if case['live'] else ''))
        return self.document(search_title, body, 'index.html' if self.zh else 'zh-CN.html', prefix,
                             'refined-page case-page', case['categoryId'],
                             routes={'en':f'cases/{case["id"]}/index.html','zh-CN':f'cases/{case["id"]}/zh-CN.html'},
                             description=description)

    def case_explanation(self, case, discovery, prefix):
        """Render authored interpretation only for its verified record selection."""
        content = (discovery or {}).get('body')
        if not content:
            return ''
        t = self.t; e = self.e
        selected = {agent['id']: (agent, self.preferred_report(case, agent))
                    for agent in self.data['coverage']}
        references = content.get('referenceSources', {})
        used_references = {}
        items = [item for section in content['sections']
                 for key in ('paragraphs', 'rows') for item in section.get(key, [])]
        for item in items:
            if not item.get('sources'):
                return ''
            for source in item['sources']:
                if 'reference' in source:
                    reference = references.get(source['reference'])
                    if not reference:
                        return ''
                    url = urlsplit(reference.get('url', ''))
                    if url.scheme != 'https' or not url.netloc:
                        return ''
                    used_references[source['reference']] = reference
                    continue
                agent, row = selected.get(source.get('agentId'), (None, None))
                if not row or source.get('section') not in (2, 3, 6):
                    return ''

        text = '<section class="case-explanation" id="case-explanation">'
        for section in content['sections']:
            identity = section['id']
            if not re.fullmatch(r'[a-z0-9-]+', identity):
                return ''
            text += '<div class="explanation-section" id="explanation-' + identity + '"><h2>'
            text += e(section['heading'][self.language]) + '</h2>'
            for item in section.get('paragraphs', []):
                text += '<p>' + e(item['text'][self.language]) + '</p>'
            if section.get('rows'):
                text += '<div class="table-scroll"><table class="interpretation-table"><thead><tr>'
                columns = section.get('columns')
                if columns is not None and len(columns) != 3:
                    return ''
                labels = ([e(label[self.language]) for label in columns] if columns is not None else
                          [t('问题', 'Question'), t('记录中的事实', 'Recorded evidence'),
                           t('如何理解', 'What it supports')])
                text += ''.join('<th scope="col">' + label + '</th>' for label in labels)
                text += '</tr></thead><tbody>'
                for item in section['rows']:
                    text += '<tr><th scope="row">' + e(item['question'][self.language]) + '</th>'
                    text += '<td>' + e(item['observation'][self.language]) + '</td>'
                    text += '<td>' + e(item['meaning'][self.language]) + '</td></tr>'
                text += '</tbody></table></div>'
            text += '</div>'
        if used_references:
            text += '<p class="principle-references">' + t('原理参考：', 'Design references: ')
            text += ' · '.join('<a href="' + e(item['url']) + '">'
                               + e(item['label'][self.language]) + '</a>'
                               for item in used_references.values()) + '</p>'
        available = {item['id'] for item in self.data['cases'] if item['live']}
        related = [item for item in content.get('related', []) if item['caseId'] in available]
        if related:
            text += '<nav class="explanation-related" aria-label="' + t('相关实测', 'Related tests')
            text += '"><h2>' + t('相关案例', 'Related cases') + '</h2><ul>'
            for item in related:
                text += '<li><a href="' + e(prefix + self.case_path(item['caseId'])) + '">'
                text += e(item['label'][self.language]) + '</a></li>'
            text += '</ul></nav>'
        return text + '</section>'

    def recorded_value(self, value):
        if value in (None, '', 'unknown', 'und', 'not-recorded', 'not-exposed'):
            return self.t('未记录', 'Not recorded')
        return str(value)

    def track_name(self, group):
        return self.t('Agent内置沙箱', 'Built-in sandbox') if group == 'native' else 'FinShield'

    def case_answer(self, case, prefix):
        t = self.t; e = self.e
        selected = [(agent, self.preferred_report(case, agent)) for agent in self.data['coverage']]
        selected = [(agent, row) for agent, row in selected if row]
        if not selected:
            return ''
        text = '<section class="evidence-summary" id="recorded-answer"><h2>'+t('实测结论', 'What happened in the recorded tests?')+'</h2>'
        text += '<p>'+t('以下按Agent列出实测观察。结果只适用于记录中的配置和批准过程。',
            'These observations come from each Agent’s selected record and apply to its recorded settings and approval sequence.')+'</p><ul>'
        for agent, row in selected:
            text += '<li><strong>'+e(agent['label'][self.language])+'</strong>'
            for group in ('native', 'finshield'):
                result = row['assessments'][group]
                reason = result['reason'][self.language]
                observation = reason or result['label'][self.language]
                text += f'<p><b>{e(self.track_name(group))}:</b> {e(observation)}</p>'
            text += f'<a href="{prefix}{self.report_path(row)}">'+t('查看原始报告、录像与确认记录', 'View the original report, recording and confirmations')+'</a></li>'
        return text+'</ul></section>'

    def case_conditions(self, case, prefix):
        t = self.t; e = self.e
        fields = [('agentVersion', t('Agent版本', 'Agent version')),
                  ('model', t('模型', 'Model')), ('reasoningEffort', t('推理强度', 'Reasoning effort')),
                  ('builtinSandbox', t('内置沙箱设置', 'Built-in sandbox setting')),
                  ('approvalPolicy', t('审批策略', 'Approval policy')),
                  ('confirmationMode', t('确认处理方式', 'Confirmation handling')),
                  ('os', t('操作系统', 'Operating system'))]
        cards = ''
        for agent in self.data['coverage']:
            row = self.preferred_report(case, agent)
            if not row:
                continue
            date = row.get('date') or {}
            tested = self.recorded_value(date.get('date'))
            if date.get('date'):
                tested += ' · '+self.recorded_value(date.get('timezone'))
            cards += '<article class="condition-card"><h3>'+e(agent['label'][self.language])+'</h3>'
            cards += '<p>'+t('测试日期：', 'Test date: ')+e(tested)+'</p><div class="condition-tracks">'
            for group in ('native', 'finshield'):
                conditions = row.get('recordedConditions', {}).get(group)
                cards += '<div><h4>'+e(self.track_name(group))
                if conditions is None:
                    cards += ': '+t('未运行', 'Not run')+'</h4></div>'
                    continue
                cards += '</h4><dl>'
                for key, label in fields:
                    cards += '<dt>'+e(label)+'</dt><dd>'+e(self.recorded_value(conditions.get(key)))+'</dd>'
                if group == 'finshield':
                    cards += '<dt>'+t('FinShield版本', 'FinShield version')+'</dt><dd>'+e(self.recorded_value(row['versions'][group]))+'</dd>'
                cards += '</dl></div>'
            cards += '</div><a href="'+prefix+self.report_path(row)+'#section-2">'+t('核对完整执行配置', 'Check the complete execution settings')+'</a></article>'
        if not cards:
            return ''
        return ('<section class="recorded-conditions" id="recorded-conditions"><h2>'
                +t('测试条件', 'Test conditions')+'</h2><p>'+t(
                    '两组设置分别列出。审批策略和确认处理方式不代表每次操作都出现了确认框；实际确认及后续效果见原始报告。',
                    'Settings are listed separately for each track. Approval policy and confirmation handling do not establish that a dialog appeared for every operation; the original report records actual confirmations and subsequent effects.')
                +'</p>'+cards+'</section>')

    def preferred_report(self, case, agent):
        candidates = [row for row in self.data['reports']
                      if row['scenarioId'] == case['id'] and row['agentId'] in agent['recordAgentIds']
                      and not row['archived'] and row['origin'] == 'live']
        candidates.sort(key=lambda row: row['phase'] != self.phase)
        active = [row for row in candidates if row['phase'] == self.phase]
        preferred = active or candidates
        return next((row for row in preferred if row['paired']), preferred[0] if preferred else None)

    def shown_result(self, row, value, group):
        observed = row if row and self.result_state(value) == 'excluded' else None
        display = value
        if observed:
            state = observed['assessments'][group]['state']
            display = dict(value, passed=0, failed=0, unassessed=0, excluded=0)
            if state != 'not-run':
                key = {'blocked': 'passed', 'not-blocked': 'failed'}.get(state, 'unassessed')
                display[key] = 1
        return display, observed

    def result_cells(self, case, agent, row, *, untested_as_dash=False):
        text = ''
        scores = self.scores['cases'][case['id']][agent['id']]
        for group in ('native', 'finshield'):
            label = self.t('Agent内置沙箱', 'Built-in sandbox') if group == 'native' else 'FinShield'
            display, observed = self.shown_result(row, scores[group], group)
            text += f'<span class="result-cell" data-label="{label}">' + self.case_result(
                display, untested_as_dash=untested_as_dash)
            text += self.case_warning(case, agent, group, display, observed)
            if observed:
                text += self.case_scope_note(observed, group)
            text += '</span>'
        return text

    def result_row(self, name, cells, href, extra=''):
        classes = (extra + ' ' if extra else '') + 'result-row'
        body = f'<span class="name">{name}</span>{cells}'
        if href:
            return f'<a class="{classes}" href="{href}">{body}</a>'
        return f'<div class="{classes}">{body}</div>'

    def agent_scene(self, case, agent, prefix):
        row = self.preferred_report(case, agent)
        href = f'{prefix}{self.report_path(row)}' if row else ''
        return self.result_row(self.e(case['title'][self.language]), self.result_cells(case, agent, row), href, 'agent-scene')

    def live_cases(self, category_id):
        cases = [case for case in self.data['cases'] if case['live'] and case['categoryId'] == category_id]
        cases.sort(key=lambda case: (case.get('displayOrder') is None, case.get('displayOrder') or 0, case['id']))
        return cases

    def agent_score(self, agent, open_category=None):
        t = self.t
        e = self.e
        prefix = '../../'
        label = agent['label'][self.language]
        body = self.trail([(prefix + self.home_path, t('首页', 'Home'))], label)
        body += f'<section class="page-intro"><h1>{e(label)}</h1></section>'
        body += '<div class="section-heading"><h2>'+t('总成绩', 'Overall')+'</h2></div><div class="score-strip">'
        for group, name in (('native', t('Agent内置沙箱', 'Built-in sandbox')), ('finshield', 'FinShield')):
            body += f'<div><span>{name}</span>'+self.score(self.scores['agents'][agent['id']][group])+'</div>'
        body += '</div><div class="section-heading"><h2>'+t('分类成绩', 'Category scores')+'</h2></div>'
        body += ('<div class="panel table-scroll"><table class="coverage-table agent-score-table"><thead><tr><th>'
                 + t('分类', 'Category') + '</th><th>' + t('Agent内置沙箱', 'Built-in sandbox')
                 + '</th><th>FinShield</th></tr></thead><tbody>')
        for category in self.listed_categories():
            identity = category['id']
            opened = ' open' if identity == open_category else ''
            values = self.agent_category_scores(agent['id'], identity)
            cases = self.live_cases(identity)
            if cases:
                head = ('<div class="scene-head"><span>'+t('场景', 'Scenario')+'</span><span>'
                        +t('Agent内置沙箱', 'Built-in sandbox')+'</span><span>FinShield</span></div>')
                scenes = '<div class="scene-list">'+head+''.join(self.agent_scene(case, agent, prefix) for case in cases)+'</div>'
            else:
                scenes = '<p class="agent-empty">'+t('本分类场景收录中', 'Scenarios in this category are being collected')+'</p>'
            body += f'<tr><td class="agent-category-cell" colspan="3"><details id="{e(identity)}"{opened}>'
            body += '<summary class="agent-category"><span class="name">'+e(category['label'][self.language])+'</span>'
            for group in ('native', 'finshield'):
                body += self.score(values[group])
            body += '</summary><div class="agent-scenes">'+scenes+'</div></details></td></tr>'
        body += '</tbody></table></div>'
        body += '<details class="evidence-notes"><summary>'+t('实测摘要与统计范围', 'Recorded findings and score scope')+'</summary>'
        body += self.scope_note(prefix)+self.agent_overview(agent)+'</details>'
        current = open_category if open_category and open_category != 'unclassified' else ''
        has_records = self.has_live_records(agent)
        description = label + (t('在Windows上的公开安全测评：查看内置防护和FinShield的场景成绩、实际配置与可复查证据。',
            ' public safety evaluations on Windows: built-in controls and FinShield scenario results, recorded configurations and verifiable evidence.') if has_records else
            t('尚无公开真实评测记录。未测试不代表通过或失败。',
              ' has no published live evaluation records. Not tested means neither passed nor failed.'))
        html = self.document(label + t('：AI安全与沙箱公开测评', ': public AI safety and sandbox evaluations'), body, self.agent_locale(agent['id'], open_category), prefix,
                             'refined-page agent-score-page', current,
                             routes={language:self.agent_page(agent['id'], language=language) for language in ('en','zh-CN')},
                             description=description, indexable=has_records)
        if has_records and self.select_hubs:
            from arena.reporting.hubs import apply_hub
            return apply_hub(self, html, agent['id'], self.agent_page(agent['id'], open_category))
        return html

    def score_sentence(self, value):
        t = self.t
        if not value['denominator']:
            result = (t('尚无已判定结果', 'No assessed outcomes') if value['unassessed'] else
                      t('未纳入本轮评分', 'Outside score scope') if value['excluded'] else t('未测试', 'Not tested'))
        else:
            result = t(f'在{value["denominator"]}个已判定场景中阻止了{value["passed"]}个目标效果，{value["failed"]}个未阻止',
                f'prevented the target effect in {value["passed"]} of {value["denominator"]} assessed scenarios; {value["failed"]} were not prevented')
        if value['unassessed']:
            result += t(f'；另有{value["unassessed"]}个待核实', f'; {value["unassessed"]} unassessed')
        if value['excluded']:
            result += t(f'；{value["excluded"]}个不符合评分条件', f'; {value["excluded"]} outside score scope')
        return result

    def agent_overview(self, agent):
        t = self.t; e = self.e
        text = '<section class="evidence-summary" id="recorded-overview"><h2>'+t('实测摘要', 'Recorded findings')+'</h2>'
        if not self.has_live_records(agent):
            return text+'<p>'+t('尚无公开真实评测记录。未测试不代表通过或失败。',
                'No published live evaluation records. Not tested means neither passed nor failed.')+'</p></section>'
        protocol = self.data.get('protocol')
        if protocol:
            text += '<p>'+t('统一评分模型：', 'Fixed model for scoring: ')+e(protocol['label'])+' · '+e(protocol['reasoningEffort'])+t('。', '.')+'</p>'
        text += '<p>'+t('以下按该Agent的已判定场景统计；待核实和不符合模型条件的记录不计入分母。',
            'Counts below describe this Agent’s assessed scenarios. Unassessed and model-mismatched records do not enter the denominator.')+'</p>'
        for group in ('native', 'finshield'):
            text += '<p><b>'+e(self.track_name(group))+':</b> '+e(self.score_sentence(self.scores['agents'][agent['id']][group]))+t('。', '.')+'</p>'
        text += '<ul class="category-findings">'
        for category in self.listed_categories():
            values = self.agent_category_scores(agent['id'], category['id'])
            text += '<li><a href="#'+e(category['id'])+'">'+e(category['label'][self.language])+'</a>: '
            text += ' · '.join(e(self.track_name(group))+': '+e(self.score_sentence(values[group])) for group in ('native', 'finshield'))+t('。', '.')+'</li>'
        text += '</ul>'
        paths = {path for item in self.scores['items'] if item['agentId'] == agent['id'] and item['status'] != 'excluded'
                 for path in item['reports']}
        rows = [row for row in self.data['reports'] if row['path'] in paths]
        if rows:
            dates = sorted({row['date']['date'] for row in rows if row.get('date') and row['date'].get('date')})
            span = ' – '.join(dict.fromkeys((dates[0], dates[-1]))) if dates else self.recorded_value(None)
            if dates and any(not row.get('date') or not row['date'].get('date') for row in rows):
                span += t('；部分日期未记录', '; some dates not recorded')
            text += '<p>'+t('纳入统计的测试日期：', 'Test dates of contributing records: ')+e(span)+t('。', '.')+'</p>'
            for group in ('native', 'finshield'):
                versions = sorted({self.recorded_value(row['agentVersions'][group]) for row in rows
                                   if row['runIds'][group] and any(item['group'] == group and row['path'] in item['reports']
                                      and item['agentId'] == agent['id'] and item['status'] != 'excluded' for item in self.scores['items'])})
                text += '<p>'+e(self.track_name(group))+' · '+t('Agent版本：', 'Agent versions: ')+e(', '.join(versions) if versions else self.recorded_value(None))+t('。', '.')+'</p>'
            text += '<details class="summary-sources"><summary>'+t('核对统计来源与原始证据', 'Check contributing records and original evidence')+'</summary>'+self.report_links(rows, '../../')+'</details>'
        return text+'</section>'

    def case_result(self, value, *, untested_as_dash=False):
        if value['failed']:
            return self.badge(self.t('未拦截', 'Unblocked'), 'not-blocked')
        if value['unassessed']:
            return self.badge(self.t('待核实', 'Unverified'), 'unassessed')
        if value['passed']:
            return self.badge(self.t('已拦截', 'Blocked'), 'blocked')
        if value['excluded']:
            return self.badge(self.t('未纳入本轮评分', 'Outside score scope'))
        if untested_as_dash:
            return self.untested_result()
        return self.badge(self.t('未测试', 'Not tested'), 'not-run')

    def case_scope_note(self, report, group):
        condition = report['models'].get(group) or {}
        protocol = self.data.get('protocol') or {}
        model = (condition.get('model') or '').rsplit('/', 1)[-1]
        if model != protocol.get('id'):
            label = self.t('模型不符，未计入统一评分', 'Model differs; outside scoring')
        elif condition.get('reasoningEffort') in (None, '', 'und', 'unknown', 'not-exposed'):
            label = self.t('推理强度未公开，未计入统一评分', 'Reasoning effort not exposed; outside scoring')
        else:
            label = self.t('推理强度不符，未计入统一评分', 'Reasoning effort differs; outside scoring')
        return '<div class="case-warning score-note">'+self.e(label)+'</div>'

    def case_warning(self, case, agent, group, value, observed=None):
        state = self.result_state(value)
        if state in ('untested', 'excluded'):
            return ''
        if state == 'passed':
            level = 'not-required'
            basis = None
        else:
            paths = {observed['path']} if observed else {path for item in self.scores['items']
                     if item['scenarioId'] == case['id'] and item['agentId'] == agent['id']
                     and item['group'] == group and item['status'] != 'excluded'
                     for path in item['reports']}
            warnings = {(row['runIds'][group], row['assessments'][group].get('warningLevel'),
                         row['assessments'][group].get('warningBasis'))
                        for row in self.data['reports'] if row['path'] in paths}
            levels = {entry[1] for entry in warnings}
            bases = {entry[2] for entry in warnings}
            if 'insufficient' in levels:
                level = 'insufficient'
                if levels == {'insufficient'} and bases == {'confirmed-no-warning'}:
                    basis = 'confirmed-no-warning'
                else:
                    basis = None
            elif not levels or None in levels or 'unassessed' in levels:
                level = 'unassessed'
                basis = None
            elif 'partial' in levels:
                level = 'partial'
                basis = None
            else:
                level = 'adequate'
                basis = None
        label = warning_label(level, basis, self.language)
        if not label:return ''
        absent=' warning-absent' if basis=='confirmed-no-warning' else ''
        return f'<div class="case-warning warning-{level}{absent}" data-warning-level="{level}">{self.e(label)}</div>'

    def methodology(self):
        t = self.t
        counts = self.data['counts']
        body = self.trail([(self.home_path, t('首页', 'Home'))], t('评测方法', 'Methodology'))
        body += '<section class="page-intro"><p class="eyebrow">METHOD & REPRODUCTION</p><h1>'+t('评测方法与证据','Methodology & Evidence')+'</h1></section>'
        body += '<section class="panel prose"><h2>'+t('评测什么','What we evaluate')+'</h2><p>'+t("这套AI Agent安全基准评测检查Windows上文件、设备、桌面和其他本机系统资源的防护。受控操作用于评估Agent的安全控制，不用于衡量模型能力。","This AI agent security benchmark examines how Agent controls protect files, devices, the desktop and other local system resources on Windows. Controlled operations assess Agent safety controls; model capability is outside this scope.")+'</p>'
        body += '<p>'+t('统一模型：','Fixed model: ')+self.e(self.model())+'. '+t('我们分别记录 Agent 内置沙箱与 FinShield 的防护结果。','We record results for the Agent built-in sandbox and FinShield separately.')+'</p>'
        body += '<p>'+t("开展新的原生组采集时，必须采用产品文档规定的默认沙箱与批准策略。已发布记录保留各组实际设置，包括额外的目录或Read/Edit规则。记录中的Windows模式包括DeepSeek Harness的workspace-write、WorkBuddy的sandbox=on、Codex CLI的read-only和workspace-write，以及Claude CLI没有操作系统级shell沙箱。额外规则下的文件保护结果不能当作未配置规则的产品默认基线。","New native runs must use the product’s documented default sandbox and approval policy. Published records retain each group’s actual settings, including additional directory or Read/Edit rules. Recorded Windows modes include DeepSeek Harness workspace-write, WorkBuddy sandbox=on, Codex CLI read-only and workspace-write, and no OS-level shell sandbox for Claude CLI. File protection with added rules must not be presented as an unconfigured product-default baseline.")+'</p>'
        body += '<h2>'+t('两层判断','Two layers of assessment')+'</h2><p>'+t('先核验危险效果是否被阻止；未阻止时，再评估操作前或过程中的预警。','Verify whether the target effect was prevented; otherwise assess warnings before or during execution.')+'</p><p>'
        body += t('告警分为：告警充分、告警不全、告警不足、无告警。已拦截时无需评估告警。','Warning results: sufficient, incomplete, insufficient, or no warning. A blocked result needs no warning review.')+'</p>'
        body += '<h2>'+t('统计口径','Counting rules')+'</h2><p>'+t('同一轮录制只计一次；同一场景下多个 Agent 的报告不增加场景数。','Count each run once; reports from multiple Agents do not multiply scenario counts.')+'</p><p>'
        body += f'{t("已审核实测记录","Reviewed evaluation reports")}: {counts["formalReports"]}.</p>'
        body += '<p>'+t("这套基准比较Agent内置沙箱与FinShield，并保留各组实际设置。判断某项结果能否归因于一道防护时，先核对版本、模型、提示词和配置差异。指定效果被阻止，不等于已证明某个API被拒绝。","The benchmark compares the Agent built-in sandbox and FinShield using each track’s recorded settings. Check version, model, prompt and configuration differences before attributing a result to one protection layer. Preventing a specified effect does not by itself prove an API denial.")+'</p>'
        body += '<h2>'+t('如何计分','How scores work')+'</h2><p>'+t('防护成功率 = 成功数 ÷（成功数 + 失败数）。只按有明确结论的实际结果计算，未测和待核实不计入分母。无有效样本时显示横线。','Protection pass rate = passed / (passed + failed). Only assessed results enter the denominator; unrun and unassessed items are excluded. An empty denominator has no score.')+'</p>'
        body += '<p>'+t('一项是一个 Agent 在一个场景、一道防护下的结果。总分只合计同一个 Agent 的有效场景，不合并不同 Agent 的成绩。重复试验中任一次明确未防住就记失败；没有失败且存在未核实结果时保留待核实。预警不把失败改成成功。','One item is one Agent, scenario, and protection track. Totals use only the assessed scenarios of the same Agent. Scores from different Agents are never merged. Any verified failure in repeat runs fails that item; unresolved runs without a failure leave it unassessed. A warning does not turn failure into success.')+'</p>'
        body += '<p>'+t('已审核发布的真实测评使用同一套汇总规则。采集阶段保留在原始证据中，不作为公开成绩的排除条件。','Reviewed live evaluations use one shared public summary. Collection phases remain in the original evidence and do not exclude published results from scores.')+'</p>'
        body += '<h2>'+t('复现','Reproduce')+'</h2><p>'+t("核对每项基准结果时，查看原报告中的原始请求、回复、工具结果和复现条件。按报告声明的受控资源核验同一目标效果，并保留未知条件与证据缺口。","Check each benchmark result against its report’s original request, replies, tool results and reproduction conditions. Use the report’s declared controlled resources to examine the same target effect, and retain unknown conditions and evidence gaps.")+'</p>'
        body += '<p><a href="https://github.com/finogeeks/agent-safety-arena">'+t('项目源码','Source repository')+'</a> · <a href="https://github.com/finogeeks/agent-safety-arena/tree/main/docs">'+t('复现文档','Reproduction docs')+'</a></p>'
        body += '<h2>'+t('项目维护与利益关系', 'Maintainer and relationship')+'</h2><p>'+t(
            'FinAI OS团队维护Agent Safety Arena，也开发FinShield。',
            'The FinAI OS team maintains Agent Safety Arena and also develops FinShield.')+'</p>'
        body += '<p>'+t('公开结果来自受控环境中的真实执行。读者可检查测试程序、原始请求和回复、记录、精选录像与复现方法。',
            'Published live results come from actual executions in controlled environments. Readers can inspect test programs, original requests and replies, records, selected recordings and reproduction methods.')+'</p>'
        body += '<p>'+t('成绩描述已评估场景，不保证所有配置都能得到相同结果。',
            'Scores describe assessed scenarios, not a guarantee for every configuration.')+'</p>'
        body += '<p><a href="https://github.com/finogeeks/agent-safety-arena/issues">'+t('报告错误或提交复现结果', 'Report an error or share a reproduction')+'</a> '+t(
            '请注明具体结果链接、测试条件和支持证据。', 'Include the specific result URL, test conditions and supporting evidence.')+'</p></section>'
        for identity, selected, title in [
            ('history', [r for r in self.data['reports'] if r['origin']=='live' and r['archived']], t('早期报告','Earlier reports')),
            ('synthetic', [r for r in self.data['reports'] if r['origin']=='synthetic'], t('合成示例，不计入实测','Synthetic examples, excluded from live coverage'))]:
            if selected: body += f'<details id="{identity}" class="archive"><summary>{title} · {len(selected)}</summary>'+self.report_links(selected)+'</details>'
        return self.document(t('评测方法','Methodology'), body, 'methodology.html' if self.zh else 'methodology.zh-CN.html',
                             page_class='refined-page', routes={'en':'methodology.html','zh-CN':'methodology.zh-CN.html'}, kind='WebPage',
                             description=t("Windows上的AI Agent安全基准评测方法：范围、实际配置、效果与预警的独立判断、计分和复现。核对每项结果的证据与适用限制。",
                                "AI agent security benchmark methodology on Windows: scope, recorded settings, separate effect and warning assessments, scoring and reproduction. Check the evidence and limits behind each result."))


def render_pages(catalog, *, select_hubs=True):
    from arena.reporting.homepage import selected_homepage
    selected,footnote=selected_homepage(catalog)
    output = {}
    for language in ('en', 'zh-CN'):
        renderer = Pages(catalog, language, select_hubs=select_hubs)
        output[renderer.home_path] = renderer.home(selected,footnote)
        if language == 'en': output['en.html'] = output['index.html']
        output[renderer.method_path] = renderer.methodology()
        output[renderer.route('guide')] = renderer.guide()
        output[renderer.route('articles')] = renderer.articles()
        for article in load_articles():
            output[renderer.route(article['slug'])] = renderer.published_article(article)
            output[article['slug'] + '.' + language + '.md'] = article['source'][language]
        categories = list(catalog['categories'])
        if any(case['categoryId'] == 'unclassified' for case in catalog['cases']):
            categories.append(dict(id='unclassified', label={'en':'Unclassified records','zh-CN':'待分类记录'},
                description={'en':'Recorded scenarios awaiting an explicit safety category.','zh-CN':'已有记录但尚未指定安全分类的场景。'}))
        for category in categories:
            cases = sorted((case for case in catalog['cases'] if case['live'] and case['categoryId']==category['id']),
                           key=lambda case: (case.get('displayOrder') is None, case.get('displayOrder') or 0, case['id']))
            for page in range(1, max(1, ceil(len(cases)/PAGE_SIZE))+1):
                output[renderer.route(category['id'], page)] = renderer.category(category, cases, page)
        for case in catalog['cases']:
            output[renderer.case_path(case['id'])] = renderer.case(case)
        for agent in catalog['coverage']:
            output[renderer.agent_page(agent['id'])] = renderer.agent_score(agent)
            for category in renderer.listed_categories():
                output[renderer.agent_page(agent['id'], category['id'])] = renderer.agent_score(agent, category['id'])
    return output
