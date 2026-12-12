#!/usr/bin/env python3
"""Fail closed on the current snapshot and frozen graph provenance; no historical builds or cold archive replay."""
from pathlib import Path
import csv, hashlib, json, re, tomllib
if not __debug__: raise RuntimeError("Assertions required")
ROOT=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
import subprocess, sys
subprocess.run([sys.executable, '-B', str(ROOT/'tools/materialize_large_files.py')], check=True)
manifest=ROOT/'CLEAN_MANIFEST.tsv'
exclude={'.lake','.git','__pycache__','CLEAN_HOST_LOGS'}
def scan():
 return {p.relative_to(ROOT).as_posix():sha(p) for p in ROOT.rglob('*') if p.is_file() and p!=manifest and not exclude.intersection(p.relative_to(ROOT).parts)}
expected={row['path']:row['sha256'] for row in csv.DictReader(manifest.open(),delimiter='\t')}
actual=scan()
assert actual==expected,('clean file mismatch',[(x,expected.get(x),actual.get(x)) for x in sorted(actual.keys()|expected.keys()) if actual.get(x)!=expected.get(x)][:15])
# Validate generated knowledge provenance, not just its own file hashes.
kb=ROOT/'PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED'
kp=kb/'KNOWLEDGE_PROJECTION.json'; kr=kb/'VALIDATION_REPORT.json'
k=json.loads(kp.read_text()); v=json.loads(kr.read_text()); reg_hash=sha(ROOT/'RESEARCH_REGISTRY.json')
assert k['source_hashes']['registry']==reg_hash==v['source_files']['registry'], 'stale knowledge registry binding'
assert k['source_hashes']==v['source_files'] and v['source_bundle_sha256']==sha(kp), 'stale knowledge report binding'
r=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text()); assert r['meta']['revision'] >= 16
ms=r['modules']; assert len(ms)==r['meta']['coverage']['lake_modules']
names={x['m']:x for x in ms}; ids={x['id']:x for x in ms}; assert len(names)==len(ids)==len(ms)
cfg=tomllib.loads((ROOT/'lakefile.toml').read_text()); default=set(cfg['defaultTargets']); libs={x['name']:x for x in cfg['lean_lib']}; assert len(libs)==r['meta']['coverage']['libraries'] and default<=libs.keys()
inv={}
for lib in cfg['lean_lib']:
 for name in lib['globs']:
  assert name not in inv
  inv[name]=((Path(lib['srcDir'])/(name.replace('.','/')+'.lean')).as_posix(),'DEFAULT' if lib['name'] in default else 'OPTIONAL')
assert set(inv)==set(names)
reg=list(csv.DictReader((ROOT/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t')); assert len(reg)==len(ms) and {x['module'] for x in reg}==set(inv)
for row in reg:
 m=names[row['module']]; p,scope=inv[m['m']]; assert (p,scope)==(row['source'],row['scope']);assert p==m['p'] and sha(ROOT/p)==row['sha256']==m.get('source_sha256_rev31',m.get('source_sha256_rev23',m.get('source_sha256_rev22',m.get('source_sha256_rev21',m.get('source_sha256_rev20',m.get('source_sha256_rev19',m.get('source_sha256_rev18',m.get('source_sha256_rev15',m.get('source_sha256_rev14',m.get('source_sha256_rev12',m.get('rev7_source_sha256'))))))))))),p
 src=(ROOT/p).read_text(); imps=re.findall(r'^(?:public\s+|private\s+)?import\s+([A-Za-z_][\w.]*)\b',src,re.M)
 assert not (set(imps)-set(names)-{'Lean','Init'}),(m['m'],imps)
 assert set(m['deps'])=={names[n]['id'] for n in imps if n in names},m['m']
# Verify explicit complete exporter import cover and its exact allow-list.
e=(ROOT/'tools/export/ExportDeps_All.lean').read_text(); imports=re.findall(r'^import ([\w.]+)$',e,re.M); todo=[names[n]['id'] for n in imports if n in names]; reached=set()
while todo:
 i=todo.pop()
 if i in reached:continue
 reached.add(i);todo.extend(ids[i]['deps'])
assert reached==set(ids)
allowed=set(re.findall(r'^  `([\w.]+),?$',e,re.M)); assert allowed==set(names)
print('PASS CLEAN integrity',len(expected),'current-source hashes',len(ms),'; Lake inventory',len(libs),'libraries; exact exporter import closure',len(ms))
# Check all current author-provided textual source anchors and premise anchors.
evs=set()
def walk(x):
 if isinstance(x,str):evs.update(re.findall(r'\b[A-Z][A-Za-z_0-9]*(?:\.[A-Za-z_0-9]+)+:\d+ [A-Za-z_][A-Za-z_.0-9\']*',x))
 elif isinstance(x,list):
  for y in x:walk(y)
 elif isinstance(x,dict):
  for k,y in x.items():
   if k not in ('original_record','original_csv_record','source_heads','main_source_rev9','source_excerpt','full_line_rev9'):walk(y)
# Historical excerpts are not current claims/anchors.
for k,x in r.items():
 if k not in ('historical_evidence_index','legacy_semantic_evidence','historical_scope_sections_rev9','negative_candidates_rev9','satzindex','praemissen_klassen'):walk(x)
lines={m['id']:(ROOT/m['p']).read_text().splitlines() for m in ms}
def anchor_ok(name,ln,decl):
 src=lines[names[name]['id']]; assert 1<=ln<=len(src),(name,ln)
 assert re.search(r'\b(?:theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+(?:\S*\.)?'+re.escape(decl.split('.')[-1].rstrip('.'))+r'(?![A-Za-z0-9_\'])',src[ln-1]),(name,ln,decl)
for ev in evs:
 name,rest=ev.split(':',1); ln,decl=rest.split(' ',1);assert name in names,ev;anchor_ok(name,int(ln),decl)
for p in r['premise_watchlist']:anchor_ok(ids[p['module']]['m'],p['line'],p['decl'])
for m in ms:
 for a in m.get('main_source_rev9',[]):
  assert '\n'.join(lines[m['id']][a['line']-1:a['end_line']]).startswith(a['source_excerpt']),(m['m'],a['decl'])
print('PASS current textual anchor validation',len(evs),'premises',len(r['premise_watchlist']),'selected source excerpts',sum(len(m.get('main_source_rev9',[])) for m in ms))

import subprocess, sys

# Keep only current source anchors and import system constraints. No archived host evidence gate.
for key, field in [('release_rev12','integrations'),('release_rev14','modules'),('release_rev15','modules'),('release_rev18','modules'),('release_rev19','modules'),('release_rev20','modules'),('release_rev21','modules'),('release_rev22','modules'),('release_rev23','modules'),('release_rev25','modules'),('release_rev26','modules'),('release_rev27','modules'),('release_rev28','modules'),('release_rev29','modules'),('release_rev30','modules'),('release_rev31','modules')]:
 for e in r['meta'][key][field]:
  m=ids[e['module_id']]; assert m['m']==e['module'] and m['p']==e['path']
  for d in e['main_declarations']: anchor_ok(m['m'],d['line'],d['name'])
for m in ms:
 if (ROOT/m['p']).read_text().startswith('module\n'):
  assert all((ROOT/ids[d]['p']).read_text().startswith('module\n') for d in m['deps']),m['m']
print('PASS current module-system boundary')

# Independent validators reload their own data. Do not retain the full registry
# and knowledge projection in the orchestrator during those subprocesses.
import gc
del r, k, v, ms, names, ids, lines, evs, x, m, e, reg, inv
gc.collect()

subprocess.run([sys.executable, "-B", str(ROOT/"PHASE_II"/"verify_order_mainthread.py")], check=True)

subprocess.run([sys.executable, '-B', str(ROOT/'PHASE_II'/'verify_current_snapshot.py')], check=True)

# Protect the independently anchored graph prefix as well as the current append.
# Standard mode only: no deep cold-archive replay or historical Lean build.
subprocess.run([sys.executable, '-B', str(ROOT/'PHASE_II'/'verify_knowledge_delta_chain.py')], check=True)
subprocess.run([sys.executable, '-B', str(ROOT/'PHASE_II'/'verify_phase_ii.py')], check=True)
subprocess.run([sys.executable, '-B', str(ROOT/'PHASE_II'/'CONSOLIDATION_R50'/'check_consolidation.py')], check=True)

# External research index is part of the current-snapshot integrity check.
subprocess.run([sys.executable, "-B", str(ROOT/"CONTINUUM_RESEARCH"/"VALIDATE_THREAD.py")], check=True)

subprocess.run([sys.executable, "-B", str(ROOT/"CONTINUUM_RESEARCH"/"VALIDATE_UNIFIED_THREAD.py")], check=True)

subprocess.run([sys.executable, "-B", str(ROOT/"tools/host/check_staged.py")], check=True)
