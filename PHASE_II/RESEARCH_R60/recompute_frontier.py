#!/usr/bin/env python3
"""Fail-closed CNNA R59 offline faden-frontier projection from exact graph and editorial seed.
Not an approval pipeline. Does not infer theorem equivalences or new thread memberships.
"""
import argparse, collections, csv, hashlib, json, pathlib, heapq, sys

def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()

def write_tsv(path, header, rows):
 with open(path,'w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t'); w.writerow(header);w.writerows(rows)

def main(root, export, out):
 root=pathlib.Path(root);export=pathlib.Path(export);out=pathlib.Path(out);out.mkdir(parents=True,exist_ok=True)
 env=export/'environment.tsv';graph=export/'fadenkarte/graph.tsv';reg=root/'RESEARCH_REGISTRY.json'
 assert env.is_file() and graph.is_file() and reg.is_file(),'missing evidence'
 x=json.loads(reg.read_text());mods={m['id']:m for m in x['modules']}; threads=sorted(x['threads'], key=lambda t:t['id']);
 assert len(threads)==70 and len(mods)==1521
 env_modules=set(); env_consts={}; envk=collections.Counter()
 with env.open(encoding='utf-8') as f:
  rdr=csv.DictReader(f,delimiter='\t')
  for r in rdr:
   if r['record']=='M':env_modules.add(r['name'])
   if r['record']=='C':env_consts[r['name']]=(r['module'],r['kind']);envk[r['kind']]+=1
 assert len(env_modules)==1521 and len(env_consts)==33176,(len(env_modules),len(env_consts))
 nodeinfo={}; depsV=collections.defaultdict(set);depsTV=collections.defaultdict(set); stats=collections.Counter()
 with graph.open(encoding='utf-8') as f:
  for raw in f:
   p=raw.rstrip('\n').split('\t');t=p[0]
   if t=='N':
    if p[1] in nodeinfo:raise ValueError('duplicate graph node '+p[1])
    nodeinfo[p[1]]=(p[2],p[3]);stats['N']+=1
   elif t in ('T','V'):
    stats[t]+=1
    if p[1]!=p[2]:
     depsTV[p[1]].add(p[2]);
     if t=='V':depsV[p[1]].add(p[2])
   else:raise ValueError('invalid graph type '+t)
 assert stats['N']==26231 and stats['T']==260499 and stats['V']==544507, stats
 assert set(nodeinfo)<=set(env_consts)
 external_edges=set()
 for u,D in depsTV.items():
  if u not in nodeinfo:raise ValueError('source graph node missing '+u)
  for v in D:
   if v not in nodeinfo:external_edges.add((u,v))
 # External names are Lean core/imported untracked dependencies; they are retained in raw graph,
 # but internal project frontier is computed on the project-induced subgraph only.
 for u in list(depsTV):depsTV[u].intersection_update(nodeinfo)
 for u in list(depsV):depsV[u].intersection_update(nodeinfo)
 names=sorted(nodeinfo);idx={n:i for i,n in enumerate(names)};N=len(names)
 vdeps=[[] for _ in range(N)];tvdeps=[[] for _ in range(N)]
 for u,D in depsTV.items():tvdeps[idx[u]]=[idx[v] for v in D]
 for u,D in depsV.items():vdeps[idx[u]]=[idx[v] for v in D]
 # Reproducible true DAG topological order, user first, prerequisites later.
 # A cycle after helper expansion is a fail-closed error, not a graph 'thread'.
 indeg=[0]*N
 for lst in tvdeps:
  for v in lst:indeg[v]+=1
 heap=[i for i,d in enumerate(indeg) if d==0];heapq.heapify(heap);topo=[]
 while heap:
  u=heapq.heappop(heap);topo.append(u)
  for v in tvdeps[u]:
   indeg[v]-=1
   if indeg[v]==0:heapq.heappush(heap,v)
 if len(topo)!=N:raise ValueError(f'T/V graph not DAG: {N-len(topo)} unresolved vertices')
 modmask=collections.defaultdict(int)
 for bit,th in enumerate(threads):
  for mid in th['modules']:
   m=mods[mid]['m'];modmask[m]|=(1<<bit)
 masks=[modmask[nodeinfo[name][0]] for name in names]
 def descend_masks(ds):
  # reach[i] contains thread membership of all STRICT transitive consumers of i
  reach=[0]*N
  for u in topo:
   bits=reach[u]|masks[u]
   for v in ds[u]:reach[v]|=bits
  return reach
 reachV=descend_masks(vdeps);reachTV=descend_masks(tvdeps)
 # local in-thread max ends in exact graph, not editorially approved goal declarations
 rows=[];summary=[];coupling=collections.Counter();affected=collections.Counter()
 for u in range(N):
  mi=masks[u]
  if mi:
   for bit in range(len(threads)):
    if mi & (1<<bit):
     tid=threads[bit]['id'];isV=not bool(reachV[u]&(1<<bit));isTV=not bool(reachTV[u]&(1<<bit));
     if isV or isTV:
      rows.append([tid,names[u],nodeinfo[names[u]][0],nodeinfo[names[u]][1],int(isV),int(isTV),'ALTE_MODULZUORDNUNG_NICHT_REVIEWFREIGEGEBEN'])
 # explicit overlaps from registry (not infer from graph)
 for th in threads:
  bit=1<<threads.index(th)
  mine=sum(bool(m&bit) for m in masks)
  fv=[r for r in rows if r[0]==th['id'] and r[4]]
  ft=[r for r in rows if r[0]==th['id'] and r[5]]
  summary.append([th['id'],th['title'],len(th['modules']),mine,len(fv),len(ft),len([r for r in fv if r[3]=='thm'])])
 # direct *consumption* of one faden's constants by another (T and V counted separately)
 active={x:tuple(i for i in range(len(threads)) if x&(1<<i)) for x in set(masks)}
 for kind,D in [('V',vdeps),('T/V',tvdeps)]:
  for u,lst in enumerate(D):
   ub=masks[u]
   if not ub:continue
   for v in lst:
    vb=masks[v]
    if not vb:continue
    # pairs of different editorial threads, overlap not a novel result
    uj=active[ub]
    vk=active[vb]
    for j in uj:
     for k in vk:
      if j!=k:coupling[(kind,threads[j]['id'],threads[k]['id'])]+=1
 # focus specific existing source landmarks and their strict V/T/V consumer status
 focus_names=['omegaRealTailTight_add','omegaRealTailTight_neg','omegaRealExterior_sum_scale',
 'omegaHaarCompletion_pair','omegaHaarCompletion_pair_converges','omegaHaarCompletion_pair_scale_right',
 'omegaHaarCompletion_pair_scale_left','omegaHaarCompletion_pair_definite',
 'omegaHaarCompletion_complete_of_named','r56_haarNamed_complete_of_choice',
 'r27TailTight_iff_exhaustion_cauchy','r27HaarRepresentable_iff_tail_of_choice',
 'r28PinnedIntegral_edge','r28PinnedIntegral_inverse','r28PinnedGradient_existsUnique',
 'r28AllHaarRepresentable_iff_edgeContracts','r57C_starOmega_G173_offdiag']
 focus=[]
 for s in focus_names:
  cand=[n for n in names if n==s or n.endswith('.'+s)]
  for n in cand:
   u=idx[n]; tset=[threads[j]['id'] for j in range(len(threads)) if masks[u]&(1<<j)]
   usedV=sum(u in d for d in vdeps);usedTV=sum(u in d for d in tvdeps)
   focus.append([n,nodeinfo[n][0],nodeinfo[n][1],';'.join(tset),usedV,usedTV, ';'.join(nodeinfo[names[v]][0] for v in tvdeps[u][:4])])
 # 70-thread thematic endpoint plate: seed landmarks plus all V-frontiers, no moving old semantics
 rows.sort(key=lambda r:(r[0],r[1]));summary.sort()
 write_tsv(out/'PROVISORISCHE_FRONTIER_70.tsv',['thread','declaration','module','kind','V_maximal','TV_maximal','review_status'],rows)
 write_tsv(out/'FADEN_STATUS_70.tsv',['thread','title','old_member_modules','graph_constants','V_frontier_all_kinds','TV_frontier_all_kinds','V_frontier_theorems'],summary)
 write_tsv(out/'FADEN_KREUZUNGEN_DIREKT.tsv',['edge_type','consumer_thread','prerequisite_thread','direct_edges'],[[*k,v] for k,v in sorted(coupling.items())])
 write_tsv(out/'ENERGIE_HAAR_ANCHORS.tsv',['declaration','module','kind','existing_member_threads','direct_V_consumers','direct_TV_consumers','first_dependencies_modules'],focus)
 report={'schema':'cnna.r60.faden-frontier.v1','status':'MECHANISCH_ABGELEITET_NICHT_REDAKTIONELL_FREIGEGEBEN',
  'source_sha256':{'environment.tsv':sha(env),'graph.tsv':sha(graph),'registry.json':sha(reg)},
  'evidence':{'modules':len(env_modules),'environment_constants':len(env_consts),'graph_nodes':N,'type_edges':stats['T'],'value_edges':stats['V'],'project_induced_graph_is_dag':True,'external_edge_references':len(external_edges)},
  'method':'A module-register member is an old thematic candidate. A frontier is a member with no STRICT transitive consumer among candidate members under V or T/V. Old memberships and inferred frontiers are NOT approved goals or theorem equivalences.',
  'counts':{'thread_count':len(threads),'old_memberships':sum(len(t['modules']) for t in threads),'candidate_frontier_rows':len(rows),'focus_anchors_matched':len(focus)},
  'outputs':{}}
 for f in ['PROVISORISCHE_FRONTIER_70.tsv','FADEN_STATUS_70.tsv','FADEN_KREUZUNGEN_DIREKT.tsv','ENERGIE_HAAR_ANCHORS.tsv']:
  report['outputs'][f]=sha(out/f)
 (out/'METADATEN.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'evidence':report['evidence'],'counts':report['counts'], 'focus':focus[:15]},ensure_ascii=False,indent=2))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('project');ap.add_argument('export');ap.add_argument('output');a=ap.parse_args(); main(a.project,a.export,a.output)
