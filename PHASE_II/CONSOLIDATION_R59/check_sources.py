#!/usr/bin/env python3
"""Fail-closed checking of R59 static source-scope findings (NOT a Lean kernel test)."""
from pathlib import Path
import json,hashlib,csv,re
R=Path(__file__).resolve().parents[2]
D=Path(__file__).resolve().parent
s=json.loads((D/'SOURCE_SCOPE_FINDINGS.json').read_text())
x=s['items']; assert len(x)==11
ids=[i['id'] for i in x]; assert len(ids)==len(set(ids))
reg=json.loads((R/'RESEARCH_REGISTRY.json').read_text())
mods={m['p'] for m in reg['modules']}
for f in x:
 p=R/f['module'];assert f['module'] in mods and p.is_file(),f
 assert hashlib.sha256(p.read_bytes()).hexdigest()==f['source_sha256'],f['id']
 lines=p.read_text().splitlines();line=lines[f['source_line']-1]
 assert re.search(r'\b(?:def|theorem|lemma|abbrev)\s+'+re.escape(f['declaration'].split('.')[-1])+r'\b',line),(f['id'],line)
 assert f['editorial_status']=='NOT_APPROVED_AS_NEW_FORMAL_THEOREM',f['id']
assert all(not f['epistemic_status'].startswith('R59_KERNEL') for f in x)
status=json.loads((D/'STATUS.json').read_text());assert status['math_source_changes']==0
print('PASS R59 static source-scope: 11/11 source hashes, line anchors, unique IDs; NO new kernel or editorial approval')
