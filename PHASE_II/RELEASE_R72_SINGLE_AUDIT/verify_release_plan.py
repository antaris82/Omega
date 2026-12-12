#!/usr/bin/env python3
"""Validate current R72 release scope and the *single* generated audit."""
import hashlib, json, re, sys, pathlib, tomllib
ROOT=pathlib.Path(__file__).resolve().parents[2]
HERE=pathlib.Path(__file__).resolve().parent
plan=json.loads((HERE/'RELEASE_PLAN.json').read_text(encoding='utf-8'))
source=ROOT/plan['changed_math_source']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert source.is_file() and sha(source)==plan['changed_math_source_sha256']
found=re.findall(r'^(def|theorem)\s+(r67C_\w+)\b',source.read_text(encoding='utf-8'),re.M)
assert [{'kind':k,'name':n} for k,n in found]==plan['audit_declarations'],('declaration drift',len(found))
audit=(HERE/'R72_ChangedSourceAudit.lean').read_text(encoding='utf-8')
assert audit.startswith('import ConsolidatedR67.HaarCompletenessSandwich\n')
queried=re.findall(r'^#print axioms LocalStar\.Rootless\.(r67C_\w+)$',audit,re.M)
assert queried==[n for k,n in found] and len(queried)==35
assert audit.count('#print axioms')==35
r=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text(encoding='utf-8'))
record=next(m for m in r['modules'] if m['m']=='ConsolidatedR67.HaarCompletenessSandwich')
assert record['source_sha256_rev31']==sha(source)
assert r['meta']['coverage']['lake_modules']==plan['anticipated_module_count']
cfg=tomllib.loads((ROOT/'lakefile.toml').read_text(encoding='utf-8'))
assert len(cfg['lean_lib'])==plan['anticipated_library_count']
assert len(r['threads'])==70
assert sum(len(t['modules']) for t in r['threads'])==1481
print('PASS source-scoped release-plan validation: 35 decls / 26 theorems / 9 definitions, 1542 modules, 247 libraries')
