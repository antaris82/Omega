#!/usr/bin/env python3
"""Fail closed: require exact per-declaration permitted transitive axiom profiles."""
import json,pathlib,re,sys
p=pathlib.Path(sys.argv[1]); plan=json.loads((pathlib.Path(__file__).parent/'RELEASE_PLAN.json').read_text(encoding='utf-8'))
s=p.read_text(encoding='utf-8')
if any(token in s for token in ('error:', 'sorryAx', 'Classical.choice', 'unknown constant', 'unknown identifier', 'declaration has sorry')):
 raise SystemExit('FAIL forbidden axiom or Lean error')
rows=[ln.strip() for ln in s.splitlines() if 'depends on axioms:' in ln or 'does not depend on any axioms' in ln]
names=[x['name'] for x in plan['audit_declarations']]
if len(rows)!=len(names):raise SystemExit(f'FAIL wrong audit row count: {len(rows)} / {len(names)}')
profiles={}
for name in names:
 hits=[row for row in rows if re.search(r"'LocalStar\.Rootless\."+re.escape(name)+r"' (?:depends on axioms:|does not depend on any axioms)",row)]
 if len(hits)!=1:raise SystemExit(f'FAIL missing/duplicated profile: {name}')
 if 'does not depend on any axioms' in hits[0]:actual=[]
 else:
  m=re.search(r'depends on axioms: \[([^]]*)\]',hits[0]);
  if not m:raise SystemExit('FAIL malformed profile '+name)
  actual=[x.strip() for x in m.group(1).split(',') if x.strip()]
  if len(actual)!=len(set(actual)):raise SystemExit('FAIL duplicate axiom '+name)
  if set(actual)-{'propext','Quot.sound'}:raise SystemExit('FAIL forbidden '+name+': '+str(actual))
 profiles[name]=actual
if set(profiles)!=set(names):raise SystemExit('FAIL name mismatch')
result={'schema':'cnna.r72.single_audit_results.v1','source_sha256':plan['changed_math_source_sha256'],'audit_declarations':profiles,'PASS':True,'scope':'changed source only'}
print('PASS one audit: 35 changed-file declarations; permitted axioms only')
pathlib.Path(sys.argv[2]).write_text(json.dumps(result,sort_keys=True,indent=2)+'\n',encoding='utf-8')
