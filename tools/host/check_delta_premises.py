#!/usr/bin/env python3
"""Validate the partial actual binder export; no registry merge or status promotion."""
import sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools'))
from premise_index import read_export
out=Path(sys.argv[1]); plan=json.loads((out/'PLAN.json').read_text()); names=set(plan['math_audit'])
from check_candidate_coverage import source_inventory
modules=source_inventory(); subset={'modules':[m for m in modules if m['m'] in names]}
if {m['m'] for m in subset['modules']}!=names: raise SystemExit('Registry module inventory stale; cannot validate partial export')
records=read_export(out/'delta_premises.log',subset)
from check_candidate_coverage import candidate_expectations
_,idx=candidate_expectations(modules,names)
assert all(n in records and records[n]['modul']==m for n,m in idx.items()),'Missing or misassigned indexed theorem'
print('PASS indexed public premise coverage:',len(idx))
print(f'PASS scoped premise export: {len(names)} modules, {len(records)} theorems, {sum(len(t["binder"]) for t in records.values())} binders; no class promotion or global merge')
