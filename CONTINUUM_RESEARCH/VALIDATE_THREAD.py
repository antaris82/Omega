#!/usr/bin/env python3
"""Validate the external research main-thread source references. No Lean test."""
from pathlib import Path
import hashlib,json,csv,collections,subprocess,sys
if not __debug__: raise RuntimeError('Assertions required')
D=Path(__file__).resolve().parent; R=D.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
t=json.loads((D/'MAIN_THREAD.json').read_text()); b=t['source_basis']; anchors=t['selected_source_anchors']
assert sha(R/'RESEARCH_REGISTRY.json')==b['registry_sha256']
reg=json.loads((R/'RESEARCH_REGISTRY.json').read_text()); assert set(t['threads'])<={a['id'] for a in reg['threads']}
g=R/b['graph_path'];assert sha(g)==b['graph_sha256']
status={r['declaration']:r for r in csv.DictReader((R/b['host_status_path']).open(),delimiter='\t')}
candidates={r['declaration']:r for r in csv.DictReader((R/b['candidate_index_path']).open(),delimiter='\t')}
node={}; adj=collections.defaultdict(set)
for l in g.open():
 a=l.rstrip('\n').split('\t')
 if a[0]=='N':node[a[1]]=a[2]
 elif a[0] in ('T','V'):adj[a[1]].add(a[2])
assert len({a['declaration'] for a in anchors})==len(anchors)
for a in anchors:
 p=R/a['path'];assert sha(p)==a['source_sha256'];assert p.read_text().splitlines()[a['line']-1].strip()==a['head']
 n=a['declaration'];s=a['status']
 if s=='PRODUCTIVE_GRAPH':assert node[n]==a['module'],a
 elif s=='ISOLATED_HOST_'+b['host_run']:assert n not in node and status[n]['status']=='isoliert_kernelgeprueft' and status[n]['module']==a['module']
 elif s=='STATIC_CANDIDATE_'+b['candidate_phase']:assert n not in node and candidates[n]['sha256']==a['source_sha256'] and int(candidates[n]['line'])==a['line'] and candidates[n]['status']=='kandidat'
 else:assert s=='SOURCE_ONLY' and n not in node
selected={a['declaration'] for a in anchors if a['status']=='PRODUCTIVE_GRAPH'}
# Exact selected reachability by dependency-first bitsets; cyclic residuals use DFS.
nodes=set(node); selected_sorted=sorted(selected); bits={n:1<<i for i,n in enumerate(selected_sorted)}
ind={n:len(adj[n]&nodes) for n in nodes}; rev=collections.defaultdict(list)
for n in nodes:
 for d in adj[n]&nodes:rev[d].append(n)
ready=[n for n in nodes if ind[n]==0]; masks={}
while ready:
 n=ready.pop();mask=bits.get(n,0)
 for d in adj[n]&nodes:mask|=masks[d]
 masks[n]=mask
 for p in rev[n]:
  ind[p]-=1
  if ind[p]==0:ready.append(p)
actual=set()
for a in selected:
 if a in masks:
  m=masks[a]&~bits[a]
  while m:
   b=m&-m;actual.add((a,selected_sorted[b.bit_length()-1]));m-=b
 else:
  seen=set();todo=list(adj[a])
  while todo:
   x=todo.pop()
   if x in seen:continue
   seen.add(x);todo.extend(adj.get(x,()))
  actual.update((a,b) for b in (seen&selected)-{a})
assert actual=={(r['dependent'],r['dependency']) for r in t['actual_selected_reachability']}
assert set(t['productive_reference_endpoints'])==selected-{b for a,b in actual}
assert dict(collections.Counter(a['status'] for a in anchors))==t['anchor_counts']
rows=list(csv.DictReader((D/'SOURCE_ANCHORS.tsv').open(),delimiter='\t'));assert len(rows)==len(anchors)
for a,row in zip(anchors,rows):
 for k in row:
  assert row[k]==('' if a[k] is None else str(a[k])),(a['declaration'],k)
assert {p['id'] for p in t['work_packages']}=={f'CT-0{i}' for i in range(1,7)}
assert subprocess.check_output([sys.executable,'-B',str(D/'EXACT_CHECK.py')])==(D/'EXACT_CHECK.log').read_bytes()
print('PASS H-CONTINUUM:',len(anchors),'source anchors;',len(selected),'productive graph references;',len(actual),'actual selected transitive relationships;',len(t['productive_reference_endpoints']),'selected structural endpoints')
print('PASS isolated/candidate evidence, source hash bindings, index, exact finite model reproduction. No new Lean test.')
