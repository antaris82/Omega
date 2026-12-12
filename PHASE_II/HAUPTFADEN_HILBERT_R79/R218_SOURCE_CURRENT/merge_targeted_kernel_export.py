#!/usr/bin/env python3
"""Merge real R218 targeted kernel T/V with current live kernel graph, fail closed."""
from pathlib import Path
import csv,sys,collections,json,hashlib
ROOT=Path(__file__).resolve().parents[3]
C=Path(__file__).resolve().parent
H=C.parent
OUT=Path(sys.argv[1]).resolve()
OLD=H/'CURRENT_KERNEL/graph.tsv'
NEW=OUT/'graph.tsv'
assert OLD.is_file() and NEW.is_file()
status=json.loads((C/'R218_SOURCE_STATUS.json').read_text())
needed=set(status['consolidated_modules_from_R81'])
mods={r['module'] for r in csv.DictReader((C/'R218_ALL_MODULES.tsv').open(),delimiter='\t')}
N={};adj=collections.defaultdict(set);lines=[];seen_rows=set()
# Exact raw rows; no synthesized T/V dependencies. R78 is a host-proven historical predecessor.
for label,src in [('CURRENT_KERNEL_HOST',OLD),('R218_NEW_KERNEL_HOST',NEW)]:
 for l in src.read_text(encoding='utf8').splitlines():
  f=l.split('\t')
  assert len(f)>=3 and f[0] in ('N','T','V')
  if f[0]=='N':
   assert len(f)==5
   if f[1] in N:
    assert N[f[1]]==(f[2],f[3],f[4]),('changed existing declaration',f[1])
   N[f[1]]=(f[2],f[3],f[4])
  else:
   assert len(f)==3
   adj[f[1]].add((f[0],f[2]))
  if l not in seen_rows:
   lines.append(l);seen_rows.add(l)
newmods={f.split('\t')[2] for f in NEW.read_text().splitlines() if f.startswith('N\t')}
assert needed<=newmods,('missing new module in kernel export',needed-newmods)
for n in ['LocalStar.Rootless.r96E_P55','LocalStar.Rootless.r96C_formTailBound','LocalStar.Rootless.r96C_layer_sq']:
 assert n in N,n
# At least one direct source (T/V) reference to each already-known foundation name,
# confirmed by exact Lean expression references rather than import-only evidence.
assert any('omegaHaarWeightedPair_block_test' in y for x,y in adj['LocalStar.Rootless.r96C_layer_sq'])
# Direct lemma source uses omegaHaarSeriesSpectral_vanish (G464)
assert any('omegaHaarSeriesSpectral_vanish' in y for x,y in adj['LocalStar.Rootless.r96C_layer_cross'])
# Reachable proof cone (T and V both typed as actual kernel references).
target='LocalStar.Rootless.r96E_P55'
seen={target};todo=[target];depth={target:0}
while todo:
 a=todo.pop()
 for k,b in sorted(adj[a]):
  if b not in seen:seen.add(b);depth[b]=depth[a]+1;todo.append(b)
(OUT/'R218_MERGED_KERNEL_TV.tsv').write_text('\n'.join(lines)+'\n',encoding='utf8')
with (OUT/'P55_KERNEL_CONE_NODES.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['declaration','module','distance_hint'])
 for n in sorted(seen):w.writerow([n,N.get(n,('EXTERNAL','',''))[0],depth.get(n,'')])
with (OUT/'P55_KERNEL_CONE_EDGES.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['relation','from','to','target_in_export'])
 for n in sorted(seen):
  for k,b in sorted(adj[n]):w.writerow([k,n,b,str(b in N).lower()])
summary={'scope':'LEAN_ENVIRONMENT_INCREMENTAL_MERGE_WITH_CURRENT_KERNEL','current_predecessor_sha256':hashlib.sha256(OLD.read_bytes()).hexdigest(),
 'targeted_sha256':hashlib.sha256(NEW.read_bytes()).hexdigest(),'new_module_count':len(needed),
 'node_count':len(N),'selected_cone_nodes_including_externals':len(seen),
 'source_lexical_cone':False,'kernel_TV':True,'target':target}
(OUT/'R218_KERNEL_GRAPH_STATUS.json').write_text(json.dumps(summary,indent=2)+'\n')
print('HOST KERNEL TV MERGE PASS',len(N),'exported nodes',len(seen),'P55 cone nodes')
