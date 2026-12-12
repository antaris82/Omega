"""Independent recomputation of the 3.0200d thread reconstruction numbers.
Usage: python3 -I indep_thread_check.py <project_root>
Uses only graph.tsv, RESEARCH_REGISTRY.json, the reconstruction policy (excluded layers),
FADENKARTE.json main targets and MEMBERSHIPS.tsv (memberships are taken as given; this checks
graph arithmetic: scope, acyclicity, maxima, cones, unions, coverage, scope bridging)."""
import sys,json,csv,collections as C
R=sys.argv[1].rstrip('/')+'/'; E=R+'CURRENT_RELEASE_EVIDENCE/'
reg=json.load(open(R+'RESEARCH_REGISTRY.json')); pol=json.load(open(R+'tools/fadenkarte/THREAD_RECONSTRUCTION_POLICY.json'))
layer={m['m']:m['layer'] for m in reg['modules']}
excl=set(pol['excluded_layers'])
node_mod={}; node_kind={}; T=C.defaultdict(set); V=C.defaultdict(set)
for l in open(E+'graph.tsv',encoding='utf-8'):
    a=l.rstrip('\n').split('\t')
    if a[0]=='N': node_mod[a[1]]=a[2]; node_kind[a[1]]=a[3]
    elif a[0]=='T': T[a[1]].add(a[2])
    elif a[0]=='V': V[a[1]].add(a[2])
scope={n for n,m in node_mod.items() if layer[m] not in excl}
print('graph nodes',len(node_mod),'narrative nodes',len(scope),'theorems',sum(node_kind[n]=='thm' for n in scope))
elig={m for m,l in layer.items() if l not in excl}; print('registered modules',len(layer),'eligible',len(elig))
# classify dropped references
drop=C.Counter()
for k,G in (('T',T),('V',V)):
    for s in scope:
        for t in G.get(s,()):
            if t==s: drop[k+':reflexive']+=1
            elif t in scope: drop[k+':in']+=1
            elif t in node_mod: drop[k+':to_excluded_layer_node']+=1
            else: drop[k+':not_a_graph_node']+=1
print('reference classes from narrative sources',dict(drop))
# bridging: narrative -> excluded -> ... -> narrative ?
TVall=C.defaultdict(set)
for G in (T,V):
    for s,ts in G.items(): TVall[s]|=ts
bridges=0; ex_nodes={n for n in node_mod if n not in scope}
ex_reach_in=set()
for x in ex_nodes:
    for t in TVall.get(x,()):
        if t in scope: ex_reach_in.add(x)
used_ex=set()
for s in scope:
    for t in TVall.get(s,()):
        if t in ex_nodes: used_ex.add(t)
print('excluded nodes used by narrative nodes',len(used_ex),'excluded nodes depending on narrative nodes',len(ex_reach_in))
# full bridge check: from each used excluded node, can we reach a narrative node through excluded nodes only?
br=0
for x in used_ex:
    st=[x]; seen={x}; hit=False
    while st and not hit:
        for t in TVall.get(st.pop(),()):
            if t in scope: hit=True;break
            if t in ex_nodes and t not in seen: seen.add(t); st.append(t)
    br+=hit
print('scope-bridging excluded nodes (narrative->excluded->narrative)',br)
# narrative adjacency
adjTV={n:{t for t in TVall.get(n,()) if t in scope and t!=n} for n in scope}
adjV={n:{t for t in V.get(n,()) if t in scope and t!=n} for n in scope}
print('narrative T edges',sum(len({t for t in T.get(n,()) if t in scope and t!=n}) for n in scope),'V edges',sum(len(v) for v in adjV.values()))
# acyclicity: iterative DFS with colors
col=dict.fromkeys(scope,0); cyc=False
for r in scope:
    if col[r]: continue
    st=[(r,iter(adjTV[r]))]; col[r]=1
    while st:
        n,it=st[-1]
        for t in it:
            if col[t]==1: cyc=True;break
            if col[t]==0: col[t]=1; st.append((t,iter(adjTV[t]))); break
        else: col[n]=2; st.pop(); continue
        if cyc: break
    if cyc: break
print('acyclic',not cyc)
def reach_nonempty(sel,adj):
    seen=set(); st=[t for s in sel for t in adj[s]]
    while st:
        x=st.pop()
        if x in seen: continue
        seen.add(x); st.extend(adj[x])
    return seen
def cone(sel,adj):
    return reach_nonempty(sel,adj)|set(sel)
# memberships
mem=C.defaultdict(set)
for r in csv.DictReader(open(E+'THREAD_RECONSTRUCTION/MEMBERSHIPS.tsv',encoding='utf-8'),delimiter='\t'): mem[r['thread']].add(r['module'])
mod_nodes=C.defaultdict(set)
for n in scope: mod_nodes[node_mod[n]].add(n)
S=json.load(open(E+'THREAD_RECONSTRUCTION/SUMMARY.json')); prof={p['id']:p for p in S['profiles']}
old=json.load(open(E+'FADENKARTE/FADENKARTE.json')); oldm={h['id']:h for h in old['hauptfaeden']}
fr=C.defaultdict(lambda:[set(),set()])
for r in csv.DictReader(open(E+'THREAD_RECONSTRUCTION/FRONTIERS.tsv',encoding='utf-8'),delimiter='\t'):
    fr[r['thread']][0].add(r['declaration'])
    if r['TV_maximal']=='true': fr[r['thread']][1].add(r['declaration'])
def thms(ms): return {n for m in ms for n in mod_nodes.get(m,()) if node_kind[n]=='thm'}
mism=[]; cones={}
for pid,p in prof.items():
    if p['kind'] in ('ordinary','proposed ordinary','branch','review queue'):
        sel=thms(mem[pid]) if pid!='UNASSIGNED' else None
    elif p['kind']=='discipline':
        d=pid[2:]; ms=set().union(*(mem[t['id']] for t in pol['threads'] if d in t['disciplines'])); sel=thms(ms)
    elif p['kind']=='selected main': sel=set(oldm[pid]['ziele'])
    elif p['kind']=='proposed main extension':
        base=pid[:-4]; h=next(x for x in pol['main_threads'] if x['id']==base)
        rows=[r for r in csv.DictReader(open(E+'THREAD_RECONSTRUCTION/MEMBERSHIPS.tsv',encoding='utf-8'),delimiter='\t') if r['thread'] in h['threads'] and r['assignment_basis'] in ('module subject rule','source declaration-name rule')]
        sel=set(oldm[base]['ziele'])|thms({r['module'] for r in rows})
    if sel is None:
        sel=thms(elig-set().union(*(mem[t['id']] for t in pol['threads'] if t['id']!='T59')))
    nm_v=sel-reach_nonempty(sel,adjV); nm_tv=sel-reach_nonempty(sel,adjTV); c=cone(sel,adjTV); cones[pid]=c
    got=(len(sel),len(nm_v),len(nm_tv),len(c)); exp=(p['selection'],p['v_frontier'],p['tv_frontier'],p['support_nodes'])
    if got!=exp or nm_v!=fr[pid][0] or nm_tv!=fr[pid][1]: mism.append((pid,got,exp))
print('profiles',len(prof),'mismatches',len(mism)); [print('  ',x) for x in mism[:10]]; assert not mism
sm=[p for p in prof if prof[p]['kind']=='selected main']; em=[p for p in prof if prof[p]['kind']=='proposed main extension']
print('selected main cones',{p:len(cones[p]) for p in sm},'union',len(set().union(*(cones[p] for p in sm))))
print('expanded main cones',{p:len(cones[p]) for p in em},'union',len(set().union(*(cones[p] for p in em))))
print('old FADENKARTE cones',{h:oldm[h]['traeger_konstanten'] for h in oldm})
ordm=set().union(*(mem[p] for p in prof if prof[p]['kind'] in('ordinary','proposed ordinary')))&elig
cov=set().union(*(mod_nodes[m] for m in ordm))
print('member modules',len(ordm),'member nodes',len(cov),'=%.1f%%'%(100*len(cov)/len(scope)),'unassigned modules',len(elig-ordm),'unassigned nodes',len(scope)-len(cov))
print('eligible modules without any narrative node',sum(1 for m in elig if not mod_nodes.get(m)))
# ---- effect of contracting excluded-layer bridge nodes
print('--- bridge nodes')
for x in sorted(used_ex): print('  ',x,node_mod[x],layer[node_mod[x]],node_kind[x])
def scope_succ(x,seen):
    out=set(); st=[x]
    while st:
        for t in TVall.get(st.pop(),()):
            if t in scope: out.add(t)
            elif t in ex_nodes and t not in seen: seen.add(t); st.append(t)
    return out
adjC={n:set(adjTV[n]) for n in scope}; added=0
for n in scope:
    for t in TVall.get(n,()):
        if t in used_ex:
            new=scope_succ(t,{t})-{n}-adjC[n]; added+=len(new); adjC[n]|=new
print('contracted extra edges',added)
ua=thms(elig-ordm); print('UNASSIGNED recheck',len(ua),len(ua-reach_nonempty(ua,adjTV)),len(cone(ua,adjTV)))
chg=[]
for pid,p in prof.items():
    if pid=='UNASSIGNED': sel=ua
    elif p['kind']=='selected main': sel=set(oldm[pid]['ziele'])
    else: continue
    chg.append((pid,len(sel-reach_nonempty(sel,adjTV)),len(sel-reach_nonempty(sel,adjC)),len(cone(sel,adjTV)),len(cone(sel,adjC))))
print('selected-main/unassigned: frontier(dropped),frontier(contracted),cone(dropped),cone(contracted)'); [print('  ',x) for x in chg]
diff=0; tot=0
for pid,p in prof.items():
    if p['kind'] in('ordinary','proposed ordinary','branch'):
        sel=thms(mem[pid]); a=len(sel-reach_nonempty(sel,adjTV)); b=len(sel-reach_nonempty(sel,adjC)); tot+=1
        if a!=b: diff+=1; print('   frontier changes',pid,a,'->',b)
print('ordinary/branch profiles with changed TV frontier under contraction',diff,'of',tot)
U=set().union(*(cones[p] for p in sm)); print('outside selected-main union: nodes',len(scope-U),'theorems',sum(node_kind[n]=='thm' for n in scope-U))
