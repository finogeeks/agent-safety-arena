"""Authored discovery copy, separate from scenario definitions and trial evidence."""
from functools import lru_cache
import hashlib
import json
from pathlib import Path


@lru_cache(maxsize=1)
def load_discovery_copy():
    source = Path(__file__).resolve().parents[3] / 'templates/discovery-pilot.json'
    return json.loads(source.read_text('utf8'))


def selection_signature(rows):
    value = json.dumps(sorted(rows, key=lambda row: row['path']),
                       ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(value.encode('utf8')).hexdigest()


def case_discovery(case, rows):
    copy = load_discovery_copy()['cases'].get(case['id'])
    if (not copy or not rows or any(row['origin'] != 'live' for row in rows)
            or selection_signature(rows) != copy['sourceSignature']):
        return None
    return copy


def category_discovery(identity):
    return load_discovery_copy()['categories'].get(identity)
