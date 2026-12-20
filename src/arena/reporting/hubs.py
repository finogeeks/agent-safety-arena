"""Reviewed hub explanations bound to their supporting source values."""
from html import escape
import json
from pathlib import Path
import re
from arena.reporting.homepage import valid_variant, render_sections, target_url, catalog_signature
from arena.reporting.scoring import score_catalog

HUB_COPY_PATH = Path(__file__).resolve().parents[3] / 'templates/hub-explanations.json'
_FOOTNOTE = {'en': 'Recorded findings', 'zh-CN': '实测解读'}


def selected_hub(page, identity):
    """Return reviewed copy only while its evidence bindings remain valid."""
    try:
        bundle = json.loads(HUB_COPY_PATH.read_text('utf8'))
        if bundle.get('scoreSignature') != catalog_signature(score_catalog(page.data)):
            return None
        variant = bundle['pages'].get(identity)
        if isinstance(variant, dict) and variant.get('claimSignature') and valid_variant(page, variant, _FOOTNOTE):
            return variant
    except (OSError, KeyError, TypeError, ValueError, IndexError, AttributeError):
        pass
    return None


def explanation(page, variant, prefix):
    text = render_sections(page, variant).replace('id="homepage-explanation"', 'id="hub-explanation"', 1)
    return re.sub(r'href="([^\"]+)"', lambda m: 'href="' +
                  (m[1] if m[1].startswith(('https:', 'http:', '#')) else prefix + m[1]) + '"', text)


def apply_hub(page, original, identity, source):
    """Replace the introduction and insert copy without changing results markup."""
    variant = selected_hub(page, identity)
    if variant is None:
        return original
    prefix = '../' * (len(Path(source).parts) - 1)
    intro_match = re.search(r'<section class="page-intro">.*?</section>', original, re.S)
    marker = '<details class="evidence-notes"' if source.startswith('agents/') else '<section class="panel discovery-index"'
    if not intro_match or original.count(marker) != 1:
        return original
    lang = page.language
    def destination(target):
        url = target_url(page, target)
        return url if url.startswith(('https:', 'http:', '#')) else prefix + url
    links = ''.join('<a href="' + escape(destination(v['target']), quote=True) + '">' +
                    escape(v['label'][lang]) + ' →</a>' for v in variant.get('topLinks', []))
    intro = '<section class="page-intro"><h1>' + escape(variant['heading'][lang]) + '</h1><p class="lead">' + escape(variant['lead'][lang]) + '</p><div class="homepage-links">' + links + '</div></section>'
    html = original.replace(intro_match[0], intro, 1).replace(marker, explanation(page, variant, prefix) + marker, 1)
    title, description = variant['searchTitle'][lang], variant['description'][lang]
    html = re.sub(r'<title>.*?</title>', lambda m: '<title>' + escape(title) + ' · Agent Safety Arena</title>', html, count=1, flags=re.S)
    for attribute, key, value in [('name', 'description', description), ('property', 'og:title', title + ' · Agent Safety Arena'), ('property', 'og:description', description)]:
        pattern = '<meta ' + attribute + '="' + key + '" content="[^"]*">'
        html = re.sub(pattern, lambda m: '<meta ' + attribute + '="' + key + '" content="' + escape(value, quote=True) + '">', html, count=1)
    def schema(match):
        obj = json.loads(match[1]); obj['name'] = title; obj['description'] = description
        return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('<', r'\u003c') + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', schema, html, flags=re.S)
