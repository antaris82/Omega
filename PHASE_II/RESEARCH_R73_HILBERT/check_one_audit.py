#!/usr/bin/env python3
"""Fail-closed validator for the only R73 candidate Lean/audit run."""
import json,re,sys,pathlib
here=pathlib.Path(__file__).resolve().parent
log=pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
expected=(here/'EVIDENCE/EXPECTED_THEOREMS.txt').read_text().splitlines()
if not expected or len(set(expected))!=len(expected):raise SystemExit('FAIL expected list invalid')
if re.search(r'\berror:|\bsorryAx\b|\bClassical.choice\b|unknown (?:identifier|constant)|declaration has sorry',log,re.I):raise SystemExit('FAIL Lean error or forbidden axiom')
rows=[line.strip() for line in log.splitlines() if 'depends on axioms:' in line or 'does not depend on any axioms' in line]
if len(rows)!=len(expected): raise SystemExit(f'FAIL wrong profile count {len(rows)}/{len(expected)}')
profiles={}
for name in expected:
    hits=[r for r in rows if ("'"+name+"'") in r and ('depends on axioms:' in r or 'does not depend on any axioms' in r)]
    if len(hits)!=1:raise SystemExit('FAIL profile missing/duplicate: '+name)
    if 'does not depend on any axioms' in hits[0]: actual=[]
    else:
        m=re.search(r'depends on axioms: \[([^]]*)\]',hits[0]);
        if m is None:raise SystemExit('FAIL invalid profile '+name)
        actual=[x.strip() for x in m.group(1).split(',') if x.strip()]
        if len(actual)!=len(set(actual)):raise SystemExit('FAIL repeated axiom '+name)
        if set(actual)-{'propext','Quot.sound'}:raise SystemExit('FAIL forbidden axiom '+name+': '+repr(actual))
    profiles[name]=actual
out={'schema':'cnna.r73.one_candidate_audit.v1','PASS':True,'profiles':profiles,'scope':'15 R73 declarations; 1 Lean process; no release approval'}
pathlib.Path(sys.argv[2]).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS 15 named profiles; no forbidden axioms')
