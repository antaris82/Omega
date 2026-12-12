#!/usr/bin/env python3
"""Validate the new main-thread navigation against the one current kernel graph."""
from pathlib import Path
import json, hashlib, re
from collections import defaultdict
ROOT=Path(__file__).resolve().parent.parent
r=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
(h,)=r['main_threads']; assert h['id']=='H-ORDER-COMPLEX-SPLIT'
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert set(h['threads']) <= {x['id'] for x in r['threads']}
g=ROOT/h['kernel_graph']; assert sha(g)==h['graph_sha256']
nodes=set(); adj=defaultdict(set)
for l in g.open():
 f=l.rstrip('\n').split('\t')
 if f[0]=='N':nodes.add(f[1])
 else:adj[f[1]].add(f[2])
def closure(names):
 seen=set(names); todo=list(seen)
 while todo:
  for n in adj.get(todo.pop(),()):
   if n not in seen:seen.add(n);todo.append(n)
 return seen
for group in ['productive_anchors','isolated_and_candidate_anchors','foundation_source_only_anchors']:
 for a in h[group]:
  p=ROOT/a['path']; assert sha(p)==a['source_sha256'],a['path']
  pattern=r'\s*(?:theorem|def|abbrev|structure|inductive)\s+'+re.escape(a['declaration'].split('.')[-1])+r'\b'
  matches=[i for i,line in enumerate(p.read_text().splitlines(),1) if re.match(pattern,line)]
  assert len(matches)==1,('missing or ambiguous declaration',a,matches)
  if a.get('line')!=matches[0]:
   print('Navigation line:',a['declaration'],matches[0],'(stored hint:',a.get('line'),')')
  assert (a['declaration'] in nodes)==(group=='productive_anchors'),a
cfg=json.loads((ROOT/'tools/fadenkarte/FAEDEN_KONFIG.json').read_text()); targets={x['id']:x['ziele'] for x in cfg['hauptfaeden']}
assert all(set(t)<=nodes for t in targets.values())
ends=h['kernel_endpoints']; selected={a['declaration'] for a in h['productive_anchors']}; assert selected<=closure(ends)
assert set(ends)<=selected and all(not (set(ends)-{n})&closure([n]) for n in ends)
a=closure(ends)&nodes
assert len(a)==h['graph_metrics']['internal_TV_cone']
if 'research_endpoint_policy' in r:
 policy_ref=r['research_endpoint_policy']; pp=ROOT/policy_ref['path']; assert sha(pp)==policy_ref['sha256']
 policy=json.loads(pp.read_text()); assert policy['graph_sha256']==sha(g)==h['graph_sha256']
 mod_by_name={l.split('\t')[1]:l.split('\t')[2] for l in g.open() if l.startswith('N\t')}
 control={n for n,m in mod_by_name.items() if m in policy['control_modules']}
 assert control<=nodes and set(h['validation_anchors'])==selected&control==set(policy['selected_control_anchors'])
 assert ends==policy['order_structural_endpoints']
 re=h['research_endpoints']; rs=selected-control; hs=set(policy['hilbert_research_selected']); he=targets['H-HILBERT']
 assert re==policy['order_research_endpoints']==targets[h['id']]
 assert he==policy['hilbert_research_endpoints']
 assert set(re)<=rs and rs<=closure(re)
 assert set(he)<=hs and hs<=closure(he) and not hs&control
 assert all(not (set(re)-{n})&closure([n]) for n in re)
 assert all(not (set(he)-{n})&closure([n]) for n in he)
 assert policy['restored_critical_endpoint'] in re
 aa=closure(re)&nodes; bb=closure(he)&nodes
 b=closure(policy['hilbert_structural_endpoints'])&nodes
 assert len(a&b)==h['graph_metrics']['shared_with_H_HILBERT_internal_TV_cone']
 assert len(aa)==h['graph_metrics']['research_internal_TV_cone']==policy['order_research_cone']
 assert len(aa&bb)==h['graph_metrics']['research_shared_with_H_HILBERT_internal_TV_cone']==policy['shared_research_cone']
 assert aa<=a and bb<=b
 print('PASS research endpoints:',len(rs),'mathematical anchors;',len(re),'order targets;',len(he),'Hilbert targets;',len(selected&control),'validation anchors retained in actual graph')
else:
 assert targets[h['id']]==ends
 b=closure(targets['H-HILBERT'])&nodes
 assert len(a&b)==h['graph_metrics']['shared_with_H_HILBERT_internal_TV_cone']
assert h['research_branches'][0]['id']=='ORD-0'
assert {'T01','T02','T03','T04','T05','T06'}<=set(h['threads'])
assert h['research_branches'][-1]['status']=='OPEN_HYPOTHESIS_NO_PHYSICS_CLAIM'
print('PASS order main thread:',len(selected),'anchors;',len(ends),'endpoints;',len(a),'internal T/V dependencies;',len(a&b),'shared with H-HILBERT')
