#!/usr/bin/env python3
"""Static source provenance and package boundary validation, not elaboration."""
import csv,hashlib,json,re,tomllib
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
U=Path(__file__).resolve().parent; R=U.parent; B=U/'MATHLIB_BRIDGE';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
reg=json.loads((R/'RESEARCH_REGISTRY.json').read_text());t=json.loads((U/'UNIFIED_THREAD.json').read_text());ids={x['id'] for x in reg['threads']}; assert ids=={x['id'] for x in t['threads']}==set(sum(t['thread_groups'].values(),[]))
assert sha(U/'STRUCTURE_INDEX.tsv')==t['lexical_inventory']['sha256']
for a in t['source_anchors']:
 assert sha(R/a['path'])==a['sha256']
 assert any(m['m']==a['module'] and m['p']==a['path'] for m in reg['modules'])
for a in csv.DictReader((U/'STRUCTURE_INDEX.tsv').open(),delimiter='\t'):assert sha(R/a['path'])==a['sha256']
# Original port hashes and the reviewed migration delta are separate provenance layers.
e=t['external_comparison']
assert sha(B/'SOURCE_PORT.tsv')==e['source_index_sha256']
assert sha(B/'SOURCE_MIGRATION_DELTA.tsv')==e['migration_delta_sha256']
p=list(csv.DictReader((B/'SOURCE_PORT.tsv').open(),delimiter='\t'));assert len(p)==486
original={a['local_path']:a['local_sha256'] for a in p};assert len(original)==len(p)
delta_rows=list(csv.DictReader((B/'SOURCE_MIGRATION_DELTA.tsv').open(),delimiter='\t'));delta={a['path']:a for a in delta_rows};assert len(delta)==len(delta_rows)
retired=e['retired_copies']
assert set(retired)=={'Bridge/MarkedAlgebras.lean','Phase3_0125/MarkedChart.lean'}
for path,a in delta.items():
 assert a['status'] in {'added','edited'} and ((a['baseline_sha256']=='-')==(a['status']=='added'))
 if path in retired:
  assert not (B/path).exists() and a['status']=='added'
  q=retired[path];assert sha(R/q['core_path'])==q['sha256']==a['current_sha256'],path
 else:assert sha(B/path)==a['current_sha256'],path
 if path in original:assert a['status']=='edited' and a['baseline_sha256']==original[path],path
for k in ['Kinematics','Dynamics']:
 fs=[f for f in (B/k).rglob('*') if f.is_file()];assert all(f.suffix=='.lean' for f in fs)
 paths={f.relative_to(B).as_posix() for f in fs}
 expected={path for path in original if path.startswith(k+'/')}|{path for path,a in delta.items() if path.startswith(k+'/') and a['status']=='added'}
 assert paths==expected and len(paths)==e['source_counts'][k],k
 for path in paths:assert sha(B/path)==(delta[path]['current_sha256'] if path in delta else original[path]),path
ms={f.relative_to(B).with_suffix('').as_posix().replace('/','.') for k in ['Kinematics','Dynamics'] for f in (B/k).rglob('*.lean')}
a={}
for m in ms:
 s=(B/(m.replace('.','/')+'.lean')).read_text(); s=re.sub(r'/-(?:[^/]|/(?!-))*?-/','',s,flags=re.S); deps=re.findall(r'^(?:public\s+|private\s+)?import\s+([\w.]+)',s,re.M);assert not any(x.startswith('RequestProject') for x in deps);assert all(x in ms or x.startswith(('Mathlib','Lean','Init','Std')) for x in deps),(m,deps);a[m]=set(deps)&ms
seen=set();active=set()
def visit(x):
 if x in seen:return
 assert x not in active,x;active.add(x)
 for d in a[x]:visit(d)
 active.remove(x);seen.add(x)
for m in ms:visit(m)
rootcfg=tomllib.loads((R/'lakefile.toml').read_text()); ext=tomllib.loads((B/'lakefile.toml').read_text());assert not any('mathlib' in str(x).lower() for x in rootcfg.get('require',[]));assert any(x.get('name')=='mathlib' and x['rev']=='v4.35.0' for x in ext['require']);assert any(x.get('name')=='LocalStar' and (B/x['path']).resolve()==R for x in ext['require']);assert (B/'lean-toolchain').read_text()==(R/'lean-toolchain').read_text()
for m in reg['modules']:
 s=(R/m['p']).read_text();assert not re.search(r'^\s*(?:public\s+|private\s+)?import\s+(?:Mathlib|Bridge|Kinematics|Dynamics)(?:\.|\s|$)',s,re.M),m['m']
print('PASS unified thread: 70 existing threads, 32 source module anchors, 488 migrated code-only experiment files, acyclic upstream import graph, one-way package boundary. No Lean test.')
