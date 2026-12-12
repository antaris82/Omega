#!/usr/bin/env python3
"""Prepare current graph navigation and registry draft from actual Lean host outputs.
Does not overwrite the project, promote hypotheses, or assert semantic canonicity."""
from pathlib import Path
import sys,json,csv,hashlib,collections
D=Path(__file__).resolve().parent; R=D.parents[1]; out=Path(sys.argv[1]);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (out/'host_build_and_audits.ok').read_text().strip()=='PASS R253 BUILD AND AUDITS'
m=json.loads((D/'MIGRATION.json').read_text());modset={x['module'] for x in m['module_migrations']}
for x in m['module_migrations']:assert sha(R/x['path'])==x['sha256'],x['path']
# Complete raw environment export + existing auxiliary-resolved graph view.
raw={}
for l in (out/'environment_export.log').open():
 if l.startswith('C\t'):
  f=l.rstrip('\n').split('\t');assert len(f)==12;assert f[1] not in raw;raw[f[1]]=(f[2],f[3])
for row in csv.DictReader((D/'DECLARATIONS.tsv').open(),delimiter='\t'):
 if row['kind']=='theorem' and row['visibility']=='public':assert raw.get(row['declaration'])==('theorem',row['module']),row
nodes={};adj=collections.defaultdict(set);counts=collections.Counter();g=out/'graph.tsv'
for l in g.open():
 f=l.rstrip('\n').split('\t');counts[f[0]]+=1
 if f[0]=='N':assert len(f)==5 and f[1] not in nodes;nodes[f[1]]=f[2]
 else:assert f[0] in ('T','V') and len(f)==3;adj[f[1]].add(f[2])
assert set(adj)<=nodes.keys() and modset<=set(nodes.values())
assert set((D/'EXPECTED_PUBLIC_THEOREMS.txt').read_text().splitlines())<=nodes.keys()
def closure(ns):
 seen=set(ns);todo=list(seen)
 while todo:
  for n in adj.get(todo.pop(),()):
   if n not in seen:seen.add(n);todo.append(n)
 return seen
reg=json.loads((out/'RESEARCH_REGISTRY_HOST_CANDIDATE.json').read_text()); h=reg['main_threads'][0];cfg=json.loads((R/'tools/fadenkarte/FAEDEN_KONFIG.json').read_text());selected=h['productive_anchors'];remain=[]
for a in h['isolated_and_candidate_anchors']:
 n=a['declaration']
 if n in nodes and nodes[n] in modset:
  a['status']='PRODUCTIVE_HOST_KERNEL_GRAPH';selected.append(a)
 else:remain.append(a)
h['isolated_and_candidate_anchors']=remain
remain=[]
for a in h['foundation_source_only_anchors']:
 if a['declaration'] in nodes:
  a['status']='PRODUCTIVE_HOST_KERNEL_GRAPH'; selected.append(a)
 else:remain.append(a)
h['foundation_source_only_anchors']=remain
sel={a['declaration'] for a in selected};assert sel<=nodes.keys();ends=sorted(sel-set().union(*(closure([n])-{n} for n in sel)));assert sel<=closure(ends)
h['kernel_endpoints']=ends;h['graph_sha256']=sha(g);h['source_basis']='R253 actual host graph; module build, all-constant audit, premise export completed; semantic review remains separate.'
for t in cfg['hauptfaeden']:
 if t['id']==h['id']:t['ziele']=ends
hil=next(t['ziele'] for t in cfg['hauptfaeden'] if t['id']=='H-HILBERT');a=closure(ends)&nodes.keys();b=closure(hil)&nodes.keys()
h['graph_metrics'].update(selected_anchor_count=len(sel),selected_maximal_endpoints=len(ends),internal_TV_cone=len(a),shared_with_H_HILBERT_internal_TV_cone=len(a&b),scope='Actual host export with auxiliary-resolved references; no semantic completeness claim')
for x in reg['modules']:
 if x['m'] in modset or x['m']=='ResearchAudit.SectorConsolidation':x['build_status']='R253_HOST_BUILD_PASS';x['formal_status']='HOST_CHECKED_PRODUCTIVE_MODULE'
reg['research_r253_consolidation'].update(status='HOST_CHECKED_PRODUCTIVE_MODULES',production_integration=True,kernel_graph_status='R253_HOST_EXPORT_PENDING_KNOWLEDGE_PROMOTION')
(out/'RESEARCH_REGISTRY_REFRESH.json').write_text(json.dumps(reg,ensure_ascii=False,indent=2)+'\n');(out/'FAEDEN_KONFIG_REFRESH.json').write_text(json.dumps(cfg,ensure_ascii=False,indent=2)+'\n')
meta={'revision':'R253','kind':'ACTUAL_HOST_AUXILIARY_RESOLVED_TV','graph_sha256':sha(g),'raw_environment_sha256':sha(out/'environment_export.log'),'premise_export_sha256':sha(out/'premises.tsv'),'source_manifest_sha256':sha(R/'tools/export/PROJECT_MODULES.tsv'),'counts':dict(counts),'order_endpoints':ends,'order_metrics':h['graph_metrics'],'status':'HOST_EXPORT_READY_FOR_REVIEW_NOT_INSTALLED'}
new_thms=set((D/'EXPECTED_PUBLIC_THEOREMS.txt').read_text().splitlines())
covered=closure(ends+hil)
new_deps=closure(set().union(*(adj[n] for n in new_thms)))
new_ends=sorted(new_thms-new_deps)
assert new_thms<=closure(new_ends), 'new theorem endpoint cover incomplete'
(out/'HOST_ENDPOINT_COVERAGE.json').write_text(json.dumps({'all_new_public_theorems':len(new_thms),'maximal_new_theorem_endpoints':new_ends,'uncovered_by_selected_main_threads':sorted(new_thms-covered),'note':'Actual host T/V reachability; unassigned endpoints require semantic thread review, not new version threads.'},ensure_ascii=False,indent=2)+'\n')
(out/'HOST_GRAPH_REFRESH.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n'); print('PASS R253 actual host graph and navigation draft:',dict(counts),len(ends),'order endpoints; promotion still pending')
