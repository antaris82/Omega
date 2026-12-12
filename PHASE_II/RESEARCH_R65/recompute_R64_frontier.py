#!/usr/bin/env python3
"""R62 source-controlled DAG frontier on R61 kernel-host export. Fast linear graph traversal.
Historical module membership is input, not an approved editorial target."""
import csv, json, hashlib, sys, time, heapq
from pathlib import Path
from collections import Counter,defaultdict
root=Path(sys.argv[1]);export=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
t0=time.perf_counter()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tsv(name,header,rows):
 with (out/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(header);w.writerows(rows)
def log(msg):print(msg,'+',round(time.perf_counter()-t0,2),'sec',flush=True)
r=json.loads((root/'RESEARCH_REGISTRY.json').read_text()); threads=sorted(r['threads'],key=lambda t:t['id']);mods={m['id']:m['m'] for m in r['modules']}
assert len(threads)==70 and len(mods)>=1526
Nmod=set(); NC={}
with (export/'environment.tsv').open() as f:
 for x in csv.DictReader(f,delimiter='\t'):
  if x['record']=='M':Nmod.add(x['name'])
  if x['record']=='C':NC[x['name']]=(x['module'],x['kind'])
assert len(Nmod)==1529 and len(NC)==33224
log('environment checked')
node={};raw=[];stats=Counter()
with (export/'fadenkarte/graph.tsv').open() as f:
 for line in f:
  q=line.rstrip('\n').split('\t');stats[q[0]]+=1
  if q[0]=='N':
   assert q[1] not in node
   node[q[1]]=(q[2],q[3])
  elif q[0] in ('T','V'):
   if q[1]!=q[2]:raw.append((q[0],q[1],q[2]))
  else:raise ValueError('invalid graph record')
assert len(node)==stats['N'] and stats['N']>=26262, stats
assert set(node)<=set(NC)
log('graph parsed')
names=sorted(node); pos={name:i for i,name in enumerate(names)};N=len(names)
tv=[set() for _ in names];vv=[set() for _ in names];external=Counter()
for typ,u,v in raw:
 i=pos[u];j=pos.get(v)
 if j is None:external[typ]+=1;continue
 tv[i].add(j)
 if typ=='V':vv[i].add(j)
log('edges internally normalized')
indeg=[0]*N
for ds in tv:
 for v in ds:indeg[v]+=1
heap=[i for i,k in enumerate(indeg) if k==0];heapq.heapify(heap)
topo=[]
while heap:
 u=heapq.heappop(heap);topo.append(u)
 for v in tv[u]:
  indeg[v]-=1
  if indeg[v]==0:heapq.heappush(heap,v)
assert len(topo)==N, f'cycle {N-len(topo)}'
log('project-induced DAG established')
modmask=defaultdict(int)
for bit,t in enumerate(threads):
 for m in t['modules']:modmask[mods[m]] |= 1<<bit
mask=[modmask[node[n][0]] for n in names]
def reach(deps):
 r=[0]*N
 for u in topo:
  b=r[u]|mask[u]
  if b:
   for v in deps[u]:r[v] |= b
 return r
rV=reach(vv);rTV=reach(tv)
log('fronts propagated')
rows=[];summary=[Counter() for _ in threads]
for u,fullname in enumerate(names):
 bits=mask[u]
 while bits:
  low=bits&-bits;bit=low.bit_length()-1;bits^=low
  isV=(rV[u]&low)==0;isTV=(rTV[u]&low)==0
  s=summary[bit];s['declarations']+=1
  if isV or isTV:
   rows.append((threads[bit]['id'],fullname,node[fullname][0],node[fullname][1],int(isV),int(isTV),'NOT_REVIEWED'))
   s['rows']+=1
   if isV:s['v_frontier']+=1
   if isTV:s['tv_frontier']+=1
   if isV and node[fullname][1]=='thm':s['v_theorems']+=1
log('70 thread frontiers enumerated')
rows.sort()
tsv('FRONTIER_70_R64.tsv',['thread','declaration','module','kind','V_maximal','TV_maximal','editorial_status'],rows)
tsv('THREADS_70_R64.tsv',['thread','title','historic_module_memberships','graph_declarations','V_maximal','TV_maximal','V_theorems'],[
 [t['id'],t['title'],len(t['modules']),summary[i]['declarations'],summary[i]['v_frontier'],summary[i]['tv_frontier'],summary[i]['v_theorems']]
 for i,t in enumerate(threads)])
revV=[[] for _ in names];revTV=[[] for _ in names]
for i,ds in enumerate(tv):
 for j in ds:revTV[j].append(i)
for i,ds in enumerate(vv):
 for j in ds:revV[j].append(i)
focus_tokens=['r60_omegaRealTailTight_scale','r61C_lagrange','r61C_haarPair_cauchySchwarz','r60_starTriangle_offdiag_of_three_distinct',
 'omegaRealTailTight_add','omegaRealTailTight_neg','omegaRealExterior_sum_scale',
 'omegaHaarCompletion_pair','omegaHaarCompletion_pair_converges','omegaHaarCompletion_complete_of_named',
 'r56_haarNamed_complete_of_choice','r27TailTight_iff_exhaustion_cauchy',
 'r27HaarRepresentable_iff_tail_of_choice','r26HaarRepresentable_iff_names_locatedTail',
 'r26EdgeNaming_iff_sequenceLifting','r31HaarRepresentable_of_lpo_uniqueBinary',
 'r28PinnedGradient_existsUnique','r57C_starOmega_G173_offdiag',
 'r62_mixedCross_converges_of_three_energy_limits','r62_directEnergy_cauchySchwarz','r62_starTriangle_realized_of_ge_three','r62_starOffdiag_nonzero',
 'r64_energyLimit_addClosed_iff_crossConvergent', 'r64_haarRepresentable_has_energyLimit',
 'r63_sumEnergyLimit_exists_iff_crossLimit_exists', 'r63_haarDirectCrossValue_eq_pair']
selected=[]
for n in names:
 if any(n==s or n.endswith('.'+s) for s in focus_tokens):
  i=pos[n]
  assigned=[threads[j]['id'] for j in range(70) if mask[i] & (1<<j)]
  direct=[names[j] for j in revV[i]]
  selected.append((n,node[n][0],node[n][1],';'.join(assigned),len(revV[i]),len(revTV[i]), ';'.join(direct[:15])))
tsv('ANCHORS_R64.tsv',['declaration','module','kind','historic_threads','V_direct_consumers','TV_direct_consumers','first_15_V_consumers'],selected)
log('targeted proof DAG anchors')
# Source-grounded fingerprints and finite stats; no semantic promotion.
meta={
 'schema':'cnna.r65.fadenfront.r64_host.v1',
 'status':'MECHANICAL_NOT_EDITORIALLY_APPROVED',
 'source_sha256':{'environment.tsv':sha(export/'environment.tsv'),'graph.tsv':sha(export/'fadenkarte/graph.tsv'), 'RESEARCH_REGISTRY.json':sha(root/'RESEARCH_REGISTRY.json')},
 'counts':{'modules':len(Nmod),'environment_constants':len(NC),'graph_nodes':N,'raw_T':stats['T'],'raw_V':stats['V'],
           'external_T_refs':external['T'],'external_V_refs':external['V'],'old_memberships':sum(len(t['modules']) for t in threads),'frontier_rows':len(rows),'anchor_rows':len(selected)},
 'interpretation':'Maximal relative to historical module membership; not a semantic endgoal, proof of theorem relevance or editorial approval.',
 'dag_acyclic':True,
 'output_sha256': {x:sha(out/x) for x in ('FRONTIER_70_R64.tsv','THREADS_70_R64.tsv','ANCHORS_R64.tsv')},
 }
(out/'METADATA.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
log('COMPLETE '+str(meta['counts']))
