"""Validate explicit, source-bound display explanations without changing evidence."""
import hashlib
from html import escape
import json
from pathlib import Path
import re

DETAIL_COPY_PATH = Path(__file__).resolve().parents[3] / 'templates/result-details.json'


def selected_editorial(record_path, record):
    """Select approved copy only for its exact report identity and source record."""
    path = Path(record_path)
    parts = path.parent.parts[-3:]
    if (path.name != 'record.json' or len(parts) != 3
            or parts[:2] != (record.get('scenarioId'), record.get('agentId'))):
        return None
    try:
        bundle = json.loads(DETAIL_COPY_PATH.read_text('utf8'))
        if bundle.get('schemaVersion') != 1:
            return None
        return valid_editorial(record, bundle['reports'].get('/'.join(parts)))
    except (OSError, KeyError, TypeError, ValueError, AttributeError):
        return None


def record_signature(record):
    return hashlib.sha256(json.dumps(record,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf8')).hexdigest()


def valid_editorial(record, candidate):
    if candidate is None:return None
    try:
        if not isinstance(candidate,dict) or candidate['recordSignature']!=record_signature(record):return None
        def bilingual(value):
            if not isinstance(value,dict) or set(value)!={'en','zh-CN'} or any(not isinstance(v,str) or not v.strip() for v in value.values()):raise ValueError('Invalid bilingual text')
        for key in ('label','searchTitle','description','purpose'):bilingual(candidate[key])
        if not isinstance(candidate['blocks'],list) or not candidate['blocks']:return None
        for block in candidate['blocks']:
            bilingual(block['heading'])
            if not isinstance(block['paragraphs'],list) or not block['paragraphs']:return None
            for paragraph in block['paragraphs']:
                bilingual(paragraph['text'])
                if not isinstance(paragraph['sources'],list) or not paragraph['sources']:return None
                for path in paragraph['sources']:
                    if not isinstance(path,str) or not path:raise ValueError('Invalid source')
                    value=record
                    for part in path.split('.'):value=value[int(part)] if isinstance(value,list) else value[part]
            for link in block.get('links',[]):
                bilingual(link['label'])
                if not re.fullmatch('section-[1-6]',link['anchor']):return None
        return candidate
    except (KeyError,ValueError,TypeError,IndexError,AttributeError):return None


def render_editorial(candidate, language):
    text='<div id="detail-editorial" class="detail-explanation">'
    for block in candidate['blocks']:
        text+='<div class="detail-explanation-block"><h3>'+escape(block['heading'][language])+'</h3>'
        text+=''.join('<p>'+escape(p['text'][language])+'</p>' for p in block['paragraphs'])
        if block.get('links'):
            text+='<p class="fine">'+' · '.join('<a href="#'+link['anchor']+'">'+escape(link['label'][language])+'</a>' for link in block['links'])+'</p>'
        text+='</div>'
    return text+'</div>'
