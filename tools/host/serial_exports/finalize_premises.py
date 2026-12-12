import hashlib,json,sys
from pathlib import Path
w,p,env,registry,out=map(Path,sys.argv[1:])
assert out.resolve() not in {registry.resolve(),(w/'RESEARCH_REGISTRY.json').resolve()}
sys.path.insert(0,str(w/'tools'))
from premise_index import read_export, merge
def sha(f):
    with f.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
r=json.loads(registry.read_text())
assert len(r['modules'])==2457
records=read_export(p,r)
actual={};attest=[];actual_modules=set()
with env.open() as f:
    for l in f:
       if l.startswith('M\t'):
           a=l.rstrip('\n').split('\t');assert len(a)==12 and a[1]==a[3] and a[1] not in actual_modules;actual_modules.add(a[1])
       elif l.startswith('C\t'):
           a=l.rstrip('\n').split('\t');assert len(a)==12 and a[1] not in actual;actual[a[1]]=(a[2],a[3])
       elif l.startswith('FULL PROJECT AXIOMS PASS:'):
           attest.append(l.strip())
assert actual_modules=={m['m'] for m in r['modules']} and len(attest)==1
assert set(records)=={d for d,(k,m) in actual.items() if k=='theorem'}
assert all(actual[d][1]==v['modul'] for d,v in records.items())
n_actual=len(records)
result=merge(r,records,host_confirmed=True,env=actual)
for m in result['modules']:
    if m.get('premise_coverage')=='Global export pending':
        m['premise_coverage']='Actual global premise export'
result['meta']['release_reconciliation_0199r'].update(phase='MODULE_AND_EXPORT_RECONCILIATION_COMPLETE',
  actual_premises_sha256=sha(p),actual_environment_sha256=sha(env),global_axiom_attestation=attest[0])
with out.open('w') as f:json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')
print(f'PASS export-backed global registry: {len(actual_modules)} modules, {n_actual} actual theorems plus {len(records)-n_actual} retained non-theorem anchors, {len(actual)} actual constants.')
