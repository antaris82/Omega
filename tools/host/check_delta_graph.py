#!/usr/bin/env python3
"""Validate scoped T/V output. It is not a complete project graph."""
import collections,json,sys
from pathlib import Path
out=Path(sys.argv[1]);plan=json.loads((out/'PLAN.json').read_text());expected=set(plan['math_audit']);nodes={};sources=set();counts=collections.Counter();g=out/'graph_delta/graph.tsv'
for l in g.open():
    f=l.rstrip('\n').split('\t');k=f[0];counts[k]+=1
    if k=='N':
        if len(f)!=5 or f[1] in nodes or f[2] not in expected:raise SystemExit('Bad/out-of-scope graph node: '+l)
        nodes[f[1]]=f[2]
    elif k in ('T','V') and len(f)==3:sources.add(f[1])
    else:raise SystemExit('Bad graph row: '+l)
if not nodes or set(nodes.values())!=expected or not sources<=nodes.keys():raise SystemExit('Incomplete scoped graph')
from check_candidate_coverage import candidate_expectations, source_inventory
idx,_=candidate_expectations(source_inventory(),expected)
assert all(nodes.get(n)==m for n,m in idx.items()),'Missing or misassigned indexed public declaration'
print('PASS indexed public T/V coverage:',len(idx))
print(f'PASS scoped actual T/V: {dict(counts)}, {len(expected)} modules; targets outside scope permitted; no full graph promotion')
