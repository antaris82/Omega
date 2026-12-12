#!/usr/bin/env python3
"""Documentation-only integrity and cross-reference checks; NOT a Lean kernel check."""
from pathlib import Path
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent.parent
FUTURE = ROOT / 'FUTURE_RESEARCH'
source = json.loads((FUTURE / 'FUTURE_TASKS.json').read_text())
registry = json.loads((ROOT / 'RESEARCH_REGISTRY.json').read_text())
assert source['schema'] == registry['future_research']['schema'] == 'cnna.future-research.v1'
assert registry['meta']['revision'] == source['root_project_rev'] == 36
assert source['archive_revision'] == registry['future_research']['archive_revision'] == 'FR-01'
tasks = source['tasks']
ids = [r['id'] for r in tasks]
assert len(ids) == len(set(ids)) == 6
assert ids == registry['future_research']['record_ids']
threads = {r['id'] for r in registry['threads']}
premises = {r['id'] for r in registry['premise_watchlist']}
for r in tasks:
    assert r['status'] == 'offen_zurueckgestellt'
    assert (FUTURE / r['file']).is_file()
    text = (FUTURE / r['file']).read_text()
    assert r['id'] in text
    assert set(r['threads']) <= threads, r['id']
    assert set(r['premises']) <= premises, r['id']
    assert r['questions'] and r['open_limit'] and r['nonclaims'] and r['strategies'] and r['reopen']
rows = list(csv.DictReader((FUTURE / 'SOURCE_ANCHORS.tsv').open(), delimiter='\t'))
assert len(rows) >= 25
for r in rows:
    p = ROOT / r['file']
    content = p.read_bytes()
    assert hashlib.sha256(content).hexdigest() == r['source_sha256'], r['file']
    lines = content.decode().splitlines()
    n = int(r['line'])
    assert 0 < n <= len(lines)
    assert lines[n-1].strip() == r['source_line']
    target = r['declaration'].split('.')[-1]
    assert re.search(r'\b' + re.escape(target) + r'(?![\w.])', lines[n-1]), r['declaration']
all_lean = list(ROOT.rglob('*.lean'))
assert len({m['p'] for m in registry['modules']}) == 1470, len(registry['modules'])
assert len(all_lean) >= 1470, len(all_lean)
assert source['authority']['math_source_changes'] == 0
assert (FUTURE / 'README.md').is_file() and (FUTURE / 'DEPENDENCY_MAP.md').is_file()
print(f'PASS future research documentation: {len(tasks)} cards, {len(rows)} verified Lean anchors, {len(registry['modules'])} Lake modules by registry; {len(all_lean)} Lean files overall')
print('NOTE this validates source-document references, not any new Lean theorem')
