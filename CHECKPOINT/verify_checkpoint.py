#!/usr/bin/env python3
import csv,hashlib,json,re,sys,subprocess
from pathlib import Path
assert __debug__
W=Path(__file__).resolve().parents[1];Q=W/'CHECKPOINT';R=W/'RECOVERY_EVIDENCE'
subprocess.run([sys.executable,'-B',str(W/'tools/materialize_large_files.py')],check=True)
sys.path.insert(0,str(W/'tools/host'))
from plan_incremental import inventory,plan,clean_hashes,sha
clean_hashes(W)
base=json.loads((R/'HOST_0200/HOST_BASELINE.json').read_text());cfg,libs,mods=inventory(W)
assert mods==base['modules'] and libs==base['libraries'] and cfg['defaultTargets']==base['defaultTargets'] and len(mods)==2463
p=plan(W,base);assert not p['changed'] and not p['affected']
print('PASS current manifest and all 2463 host module hashes; zero registered source delta')
# Verify all current original incoming SHA256 manifests in the expanded latest/annex evidence.
for name in ('HOST_0199R','HOST_0198a'):
 root=R/name; count=0
 for line in (root/'SHA256SUMS_ALL').read_text().splitlines():
  h,rel=line.split(maxsplit=1);path=root/rel.lstrip('*');assert path.is_file() and sha(path)==h,(name,rel);count+=1
 print('PASS',name,'original SHA256SUMS_ALL',count)
# Integrated profile tables are kept separate from historical isolated records.
def table(p):return list(csv.DictReader(p.open(),delimiter='\t'))
rows=[]
for name,n in [('HOST_CONFIRMED_0197_INTEGRATED.tsv',41),('HOST_CONFIRMED_0198.tsv',56),('HOST_CONFIRMED_0199_INTEGRATED.tsv',21)]:
 t=table(R/name);assert len(t)==n
 for r in t:
  assert mods[r['module']]['sha256']==r['source_sha256'],r['declaration']
  assert sha(R/r['log'])==r['log_sha256'],r['declaration']
  assert set(filter(None,(s.strip() for s in r['axioms'].split(','))))<={'propext','Quot.sound'}
 rows+=t
assert len({r['declaration'] for r in rows})==118
isolated=table(R/'HOST_CONFIRMED_0199.tsv');assert {r['declaration']:r['axioms'] for r in isolated}=={r['declaration']:r['axioms'] for r in rows[-21:]}
print('PASS 118 integrated declaration source/log bindings; 21 isolated/integrated profile matches')
F=W/'CONTINUUM_RESEARCH/MATHLIB_BRIDGE/FOIL_CONTINUUM_0199';log=F/'FOIL_CONTINUUM_VALIDATION.log';text=log.read_text();rows=table(F/'ENDPOINTS.tsv');assert len(rows)==20
for r in rows:
 assert sha(F/r['source'])==r['source_sha256'] and sha(log)==r['log_sha256']
 assert re.search(r'^#print axioms '+re.escape(r['declaration'])+r'$',(F/r['source']).read_text(),re.M)
 assert re.search(r"^'"+re.escape(r['declaration'])+r"' depends on axioms: \["+re.escape(r['axioms'])+r"\]$",text,re.M)
 assert ('Classical.choice' in r['axioms'])==(r['status']=='DOT_ISOLATED_CLASSICAL')
assert len({r['declaration'] for r in rows})==20 and sum(r['status']=='DOT_ISOLATED_NATIVE' for r in rows)==3
assert not any('FOIL_CONTINUUM_0199' in m['source'] or 'MATHLIB_BRIDGE' in m['source'] for m in mods.values())
print('PASS 20 supplied Dot endpoint bindings; 3 native / 17 classical, not core-registered')
anchors=table(W/'CONTINUUM_RESEARCH/CLASSICAL_REALIZATION_SOURCE_ANCHORS.tsv');assert len(anchors)==35
for r in anchors:
 rel=r['source'].removeprefix('CNNA_Phase_3.0198/')
 # The old bridge contract is an immutable historical source anchor, not the current editorial guide.
 if rel=='CONTINUUM_RESEARCH/MATHLIB_BRIDGE/BRIDGE_CONTRACT.md':
  assert r['sha256']=='52ff17fb3380c221ccf999b9133d4208943ee8506133a250470b2c13a1553182'
  rel='CONTINUUM_RESEARCH/MATHLIB_BRIDGE/HISTORICAL_EVIDENCE/BRIDGE_CONTRACT_0198.md'
 if rel=='CONTINUUM_RESEARCH/MATHLIB_BRIDGE/BUILD_VERDICT.md':
  assert r['sha256']=='a0ae196bae1660d5d01c67a38d01cc97d3b61d2ec37d7c5abf6a4f70eae369a9'
  rel='CONTINUUM_RESEARCH/MATHLIB_BRIDGE/HISTORICAL_EVIDENCE/BUILD_VERDICT_0198.md'
 assert sha(W/rel)==r['sha256'],rel
print('PASS 35 classical-realization source anchors')
counts={k:set() for k in ('N','T','V')}
for r in table(Q/'GRAPH_INPUTS.tsv'):
 path=W/r['path'];assert sha(path)==r['sha256']
 for line in path.open():
  a=line.rstrip('\n').split('\t');k=a[0]
  if k=='N':counts[k].add(a[1])
  elif k in ('T','V'):counts[k].add((a[1],a[2]))
assert {k:len(v) for k,v in counts.items()}=={'N':37246,'T':413641,'V':891453}
print('PASS actual host graph union: N 37246 / T 413641 / V 891453 (not a fresh global export)')
del counts
subprocess.run([sys.executable,'-B',str(W/'tools/host/check_staged.py')],check=True)
from verify_current_evidence import verify
verify()
subprocess.run([sys.executable,'-B',str(Q/'verify_comparison_0200b.py')],check=True)
subprocess.run([sys.executable,'-B',str(Q/'verify_release_0200c.py')],check=True)
subprocess.run([sys.executable,'-B',str(Q/'verify_full_comparison_brotkasten.py')],check=True)
print('Native reproduction and scoped/full imported comparison replay evidenced; semantic/editorial review open.')
print('PASS STATIC CONSOLIDATED CHECKPOINT WITH HOST EVIDENCE')
