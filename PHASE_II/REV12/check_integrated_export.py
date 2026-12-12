import csv, io, json, sys, zipfile, os, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
r=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
baseline_path=Path(os.environ['CNNA_REV10_HOST_ZIP'])
assert hashlib.sha256(baseline_path.read_bytes()).hexdigest()==r['meta']['phase_ii']['host_archive_sha256']
with zipfile.ZipFile(baseline_path) as z:
    baseline=list(csv.DictReader(io.StringIO(z.read('HOST_RUN_REV10/CLEAN_HOST_LOGS/environment_export.log').decode()),delimiter='\t'))
# Host output can include diagnostics before the header; select exactly the TSV section.
lines=Path(sys.argv[1]).read_text().splitlines()
header=next(l for l in lines if l.startswith('record\tname\t'))
rows=list(csv.DictReader([header]+[l for l in lines if l.startswith(('M\t','C\t'))],delimiter='\t'))
a={x['name']:x for x in baseline if x['record']=='C'}
b={x['name']:x for x in rows if x['record']=='C'}
assert len(a)==32062 and len(b)>len(a)
assert set(a)<=set(b),('missing baseline constants',sorted(set(a)-set(b))[:10])
import re
# Rev12 (Claude): bei Bedarf erzeugte Hilfskonstanten (realizeConst) entstehen in jedem benutzenden Modul;
# der Export ordnet sie dem zuerst geladenen zu. Für sie ist nur die Modulzuordnung importreihenfolgeabhängig.
REALIZED=re.compile(r'(congr_simp|eq_def|eq_unfold|eq_\d+|induct|mutual_induct|fun_cases|sizeOf_spec)$')
relocated=[]
for n,x in a.items():
    y=b[n]
    for k in ('kind','typeHash','valueHash'):
        assert x[k]==y[k],(n,k,x[k],y[k])
    if x['module']!=y['module']:
        assert REALIZED.search(n.rsplit('.',1)[-1]),(n,'module',x['module'],y['module'])
        relocated.append((n,x['module'],y['module']))
    for k in ('typeDeps','valueDeps','allTypeDeps','allValueDeps'):
        assert set(x[k].split())==set(y[k].split()),(n,k)
new=set(b)-set(a)
integrations=r['meta']['release_rev12']['integrations']+r['meta'].get('release_rev14',{}).get('modules',[])+sum([r['meta'].get('release_rev'+str(n),{}).get('modules',[]) for n in (15,18,19,20,21,22,23,25,26,27,28)],[])
expected={x['module'] for x in integrations}
assert {b[n]['module'] for n in new}==expected
for entry in integrations:
    for d in entry['main_declarations']:
        row=b[d['name']]
        assert row['module']==entry['module'] and row['kind']=='theorem' and row['valueHash']!='0',d
assert not any(b[n]['kind'] in ('axiom','opaque') for n in new)
print('PASS baseline export preservation',len(a),'old constants;',len(new),'new constants; all named main theorems visible; realized auxiliaries relocated:',len(relocated))
for r_ in relocated: print('  relocated realized constant (identical type/value/deps):',*r_)
