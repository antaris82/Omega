#!/usr/bin/env python3
"""Reconstruct current subject navigation and exact relative graph frontiers.
The editorial policy is not a theorem, a semantic review, or a premise discharge.
All inputs are current source/registry/host-export bindings. Historical registry remains immutable.
"""
import argparse
import collections as C
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
E = ROOT / 'CURRENT_RELEASE_EVIDENCE'
HERE = Path(__file__).resolve().parent
OUT = E / 'THREAD_RECONSTRUCTION'
POL = HERE / 'THREAD_RECONSTRUCTION_POLICY.json'
TEMPLATE = HERE / 'thread_explorer_template.html'
EXPLORER = ROOT / 'docs/THREAD_EXPLORER.html'

def sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f, 'sha256').hexdigest()
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def jdump(x): return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
def require(c, msg):
    if not c: raise ValueError(msg)
def token_text(name, strip=False):
    # Token starts: string start, CamelCase/acronym transitions, letter/digit changes, and positions after removed '_' or '.'.
    out=[];starts=set();cut=True
    for ch in name:
        if strip and ch=='_': cut=True; continue
        if ch=='.': out.append(ch); cut=True; continue
        i=len(out)
        if cut: starts.add(i)
        elif out:
            a=out[-1]
            if (a.islower() and ch.isupper()) or (a.isalpha()!=ch.isalpha()): starts.add(i)
            elif i>=2 and out[-2].isupper() and a.isupper() and ch.islower(): starts.add(i-1)
        out.append(ch); cut=False
    return ''.join(out),starts
def token_search(rx, name, compound=None, strip=False):
    # A subject pattern must begin at a token start; mid-token hits (e.g. 'lie' in 'Families') are rejected
    # unless the thread lists an explicit compound pattern in the policy.
    text,starts=token_text(name,strip)
    if compound is not None:
        hit=compound.search(text)
        if hit: return hit
    return next((m for i in sorted(starts) if (m:=rx.match(text,i))),None)

def calculate():
    reg = load(ROOT/'RESEARCH_REGISTRY.json'); policy = load(POL); status=load(E/'STATUS.json')
    graph=E/'graph.tsv'; oldmap=E/'FADENKARTE/FADENKARTE.json'
    bindings={p.relative_to(ROOT).as_posix():sha(p) for p in (ROOT/'RESEARCH_REGISTRY.json', graph, E/'environment.tsv', E/'premises.tsv', E/'FADEN_CONFIG_CURRENT.json',oldmap,ROOT/'tools/export/PROJECT_MODULES.tsv',POL,TEMPLATE,Path(__file__), ROOT/'RECOVERY_EVIDENCE/HOST_0200/ENDPOINTS.tsv')}
    for key in ('graph','environment','premises'):
        require(bindings[f'CURRENT_RELEASE_EVIDENCE/{key}.tsv']==status[f'global_{key}_sha256'],f'Unbound {key}')
    old=load(oldmap); require(old['provenienz']['registry_sha256']==bindings['RESEARCH_REGISTRY.json'] and old['provenienz']['graph_sha256']==bindings['CURRENT_RELEASE_EVIDENCE/graph.tsv'],'Prior map provenance mismatch')
    mods={m['m']:m for m in reg['modules']}; byid={m['id']:m for m in mods.values()}
    host={r['module']:r for r in csv.DictReader((ROOT/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t')}
    require(set(host)==set(mods),'Module inventory mismatch')
    eligible={m for m,v in mods.items() if v['layer'] not in policy['excluded_layers']}
    defs={}; counts=C.Counter(); rawT=C.defaultdict(set); rawV=C.defaultdict(set)
    with graph.open(encoding='utf-8') as f:
        for l in f:
            a=l.rstrip('\n').split('\t'); k=a[0]
            if k=='N':
                require(a[1] not in defs and a[2] in mods,'Graph node collision or unknown module')
                defs[a[1]]=(a[2],a[3]);counts[k]+=1
            elif k in ('T','V'):
                (rawT if k=='T' else rawV)[a[1]].add(a[2]);counts[k]+=1
    require(dict(counts)==status['graph_counts'],'Graph census mismatch')
    names=sorted(n for n,v in defs.items() if v[0] in eligible); ix={n:i for i,n in enumerate(names)}
    N=len(names); require(N==old['provenienz']['included_nodes'],'Narrative scope mismatch')
    modnames=sorted(mods); mid={m:i for i,m in enumerate(modnames)}
    owner=[mid[defs[n][0]] for n in names]; kinds=[defs[n][1] for n in names]
    module_nodes=C.defaultdict(set)
    for i,m in enumerate(owner):module_nodes[m].add(i)
    # The graph contains contracted references. Keep only the declared narrative scope,
    # exclude reflexive references, count ignored out-of-scope edges separately.
    T=[];V=[];ignored=C.Counter()
    for n in names:
        for k,r,out in [('T',rawT,T),('V',rawV,V)]:
            v=r.get(n,set()); inside=sorted(ix[x] for x in v if x in ix and x!=n);out.append(inside)
            ignored[k]+=len(v)-len(inside)
    del rawT,rawV,defs
    TV=[sorted(set(t)|set(v)) for t,v in zip(T,V)]
    indeg=[0]*N
    for ds in TV:
        for d in ds:indeg[d]+=1
    q=C.deque(i for i,d in enumerate(indeg) if not d); order=[]
    while q:
        i=q.popleft();order.append(i)
        for d in TV[i]:
            indeg[d]-=1
            if not indeg[d]:q.append(d)
    require(len(order)==N,'Cycle in current narrative graph; strict maxima require explicit SCC review')
    # Full registered source scan, not phase chronology or old memberships alone.
    rules={x['id']:re.compile(x['patterns'],re.I) for x in policy['threads']}
    compounds={k:re.compile(v,re.I) for k,v in policy.get('compound_patterns',{}).items()}
    prior=C.defaultdict(set)
    for t in reg['threads']:
        for m in t['modules']:prior[byid[m]['m']].add(t['id'])
    require({t['id'] for t in reg['threads']}=={x['id'] for x in policy['threads'] if x['id'] <= 'T70'},'Historical inventory changed')
    memberships=C.defaultdict(dict); module_evidence=[]; unassigned=[]; source_anchors={}; classification=C.Counter()
    # Normalize only separators, not theorem meanings. Source name match uses declaration heads,
    # not occurrences in a proof body or imported statements.
    lex=re.compile(r'^\s*(?:(?:private|protected|public|noncomputable|unsafe|local|partial)\s+)*(?:theorem|lemma|def|abbrev|structure|inductive|class)\s+([\w.\u0080-\uffff\']+)',re.M)
    for m in modnames:
        p=ROOT/mods[m]['p']; h=sha(p)
        require(h==host[m]['sha256'],'Source binding mismatch: '+m)
        source=p.read_text(encoding='utf-8'); anchors=[(a.group(1),source.count('\n',0,a.start())+1) for a in lex.finditer(source)]
        if m not in eligible: continue
        available={names[i].rsplit('.',1)[-1] for i in module_nodes[mid[m]]}
        anchors=[(a,l) for a,l in anchors if a.rsplit('.',1)[-1] in available]
        source_anchors[m]=anchors
        label=m.rsplit('.',1)[-1]; exact=[]
        # direct evidence from names in current source; matched source heads are shown even if only basename matched
        for tid,rx in rules.items():
            if tid=='T59':continue # infrastructure is separate
            hit=token_search(rx,label,compounds.get(tid))
            hds=[(a,l) for a,l in anchors if token_search(rx,a,compounds.get(tid),strip=True)]
            if hit:
                memberships[tid][m]=['module subject rule',hit.group(0),hds[:5]]; exact.append(tid)
            elif len(hds)>=2 and len(hds)*4>=max(1,len(anchors)):
                memberships[tid][m]=['source declaration-name rule',rx.pattern,hds[:5]];exact.append(tid)
        # Keep the older classifications as explicitly inherited candidates if not reconfirmed by a rule.
        for tid in sorted(prior[m]):
            if tid!='T59' and m not in memberships[tid]:memberships[tid][m]=['historical membership only','',[]]
        if not exact and not prior[m]:unassigned.append(m)
        classification['matched_modules']+=bool(exact)
        classification['historical_only_modules']+=bool(not exact and prior[m])
    # T59 is infrastructure, separately scoped; do not make verification nodes mathematical nodes.
    for m in modnames:
        if m not in eligible or 'T59' in prior[m]:memberships['T59'][m]=['infrastructure or historical audit membership','',[]]
    submap={x['id']:x for x in policy['subthreads']}
    def rootthread(s):
        seen=set()
        while s in submap:
            require(s not in seen,'Subthread cycle');seen.add(s);s=submap[s]['parent']
        require(s in rules,'Unknown subthread parent');return s
    # Match branches in the ordinary root scope; include each nested branch in its parent.
    for x in policy['subthreads']:
        s=x['id']; rx=re.compile(x['patterns'],re.I)
        memberships[s]={m:['branch subject rule',token_search(rx,m.rsplit('.',1)[-1]).group(0),[]]
                        for m in memberships[rootthread(s)] if token_search(rx,m.rsplit('.',1)[-1])}
    for s in submap:
        par=submap[s]['parent']
        while par in submap:
            for m in memberships[s]:memberships[par].setdefault(m,['nested branch membership',s,[]])
            par=submap[par]['parent']
    for s,x in submap.items():require(set(memberships[s])<=set(memberships[x['parent']]),'Branch containment mismatch')
    for tid, anchors in policy['anchor_examples'].items():
        for n in anchors:
            require(n in ix and modnames[owner[ix[n]]] in memberships[tid],f'Anchor missing: {tid}/{n}')
    # Profiles store complete relative theorem maxima, not merely first alphabetic hits.
    profiles=[]; seeds=[]; selections=[]
    def add_profile(id,title,kind,ms,ds=(),parent=None,baseline=None):
        s=set().union(*(module_nodes[mid[m]] for m in ms if mid[m] in module_nodes)) if ms else set()
        selected={i for i in s if kinds[i]=='thm'}
        if baseline is not None: selected=set(baseline)
        profiles.append(dict(id=id,title=title,kind=kind,disciplines=list(ds),parent=parent,modules=sorted(mid[m] for m in ms),member_nodes=len(s),member_theorems=sum(kinds[i]=='thm' for i in s)))
        seeds.append(s); selections.append(selected)
    for t in policy['threads']:
        add_profile(t['id'],t['title'],'ordinary' if t['id']<='T70' else 'proposed ordinary',memberships[t['id']],t['disciplines'])
    for s in policy['subthreads']:
        add_profile(s['id'],s['title'],'branch',memberships[s['id']],next(t['disciplines'] for t in policy['threads'] if t['id']==rootthread(s['id'])),s['parent'])
    for d,l in policy['discipline_labels'].items():
        ms=set().union(*(set(memberships[t['id']]) for t in policy['threads'] if d in t['disciplines']))
        add_profile('D-'+d,l,'discipline',ms,[d])
    oldm={h['id']:h for h in old['hauptfaeden']}
    for h in policy['main_threads']:
        initial={ix[n] for n in oldm[h['id']]['ziele']};ms={modnames[owner[i]] for i in initial}
        add_profile(h['id'],h['title'],'selected main',ms,baseline=initial)
        # Reconstruct a broader current candidate by collecting theorem nodes of direct subject/source matches.
        # No inherited-only scope added; these are proposals, not reviewed positive endpoints.
        ext={m for tid in h['threads'] for m,e in memberships[tid].items() if e[0] in ('module subject rule','source declaration-name rule')}
        s=set().union(*(module_nodes[mid[m]] for m in ext)) if ext else set()
        extended=initial|{i for i in s if kinds[i]=='thm'}
        add_profile(h['id']+'-EXT',h['title']+' — expanded candidate','proposed main extension',ext|ms,baseline=extended)
        profiles[-1]['related_threads']=h['threads']
    add_profile('UNASSIGNED','Unassigned current source modules','review queue',unassigned)
    # For graph-relative maxima: propagate a bit per profile from all selected theorem nodes
    # down the entire DAG. Incoming bits encode a distinct selected user connected by a nonempty path.
    # Because it is a DAG, no selected node can propagate its own bit to itself.
    bits=[0]*N
    for k,s in enumerate(selections):
        for i in s:bits[i]|=1<<k
    def maxima(adj):
        reached=[0]*N
        for i in order:
            x=reached[i]|bits[i]
            if x:
                for d in adj[i]:reached[d]|=x
        return [[i for i in sorted(s) if not (reached[i]>>k)&1] for k,s in enumerate(selections)]
    vf=maxima(V);tvf=maxima(TV)
    def closure(s,adj=TV):
        seen=set(s);todo=list(s)
        while todo:
            for i in adj[todo.pop()]:
                if i not in seen:seen.add(i);todo.append(i)
        return seen
    # Countercheck the frontier algorithm independently on each selected set: the maximal set covers
    # every selected node by reachability and no two distinct maxima reach one another.
    # The latter is checked by one propagation of frontier bitsets; avoid quadratic DFS.
    def check_frontiers(fronts,adj):
        fbits=[0]*N
        for k,front in enumerate(fronts):
            for i in front:fbits[i]|=1<<k
        reached=[0]*N
        for i in order:
            require(not (reached[i]&fbits[i]),'Nonmaximal frontier')
            x=reached[i]|fbits[i]
            if x:
                for d in adj[i]:reached[d]|=x
        for k,s in enumerate(selections):
            require(all(((reached[i]|fbits[i])>>k)&1 for i in s),'Frontier does not cover selection')
    check_frontiers(vf,V);check_frontiers(tvf,TV)
    theorem_records=reg['satzindex']; ratings=reg['praemissen_klassen']
    # Use direct registry class-head rating only; never infer discharge from an ancestor.
    class_keys=sorted(ratings); classid={c:i for i,c in enumerate(class_keys)}
    classdata=[[c,ratings[c]['kanonizitaet']] for c in class_keys]
    flags=[]; theorem_status=[]; open_classes=[]
    for i,n in enumerate(names):
        r=theorem_records.get(n,{})
        if kinds[i]=='thm':require(r and r['modul']==modnames[owner[i]],'Missing exact theorem owner '+n)
        ks={b.get('klasse') for b in r.get('binder',[]) if b.get('klasse') in ratings}
        oc=sorted(classid[x] for x in ks if ratings[x]['kanonizitaet']!='kanonisch_im_geltungsbereich')
        open_classes.append(oc);flags.append(bool(oc)); theorem_status.append(r.get('kanonizitaet',''))
    cones=[]
    for k,p in enumerate(profiles):
        s=selections[k];cone=closure(s); cones.append(cone)
        require(set(tvf[k])<=set(vf[k]),'T/V frontier should be contained in V frontier')
        p.update(selection=len(s),v_frontier=len(vf[k]),tv_frontier=len(tvf[k]),support_nodes=len(cone),support_theorems=sum(kinds[i]=='thm' for i in cone),selected_with_rated_open_class=sum(flags[i] for i in s),frontier_with_rated_open_class=sum(flags[i] for i in tvf[k]))
        if p['kind']=='selected main':require(len(cone)==oldm[p['id']]['traeger_konstanten'],'Old main cone reproduction mismatch')
        if p['kind'] in ('ordinary','proposed ordinary'):
            oldset={m for m in eligible if p['id'] in prior[m]}
            newset=set(memberships[p['id']]) & eligible
            p.update(previous_modules=len(oldset),matched_modules=sum(memberships[p['id']][m][0] in ('module subject rule','source declaration-name rule') for m in newset),added_modules=len(newset-oldset),historical_only_modules=sum(memberships[p['id']][m][0]=='historical membership only' for m in newset))
    # Per-view overlaps between ordinary and main profiles, union counts (no double counting).
    ordinary=[i for i,p in enumerate(profiles) if p['kind'] in ('ordinary','proposed ordinary')]
    msel=[i for i,p in enumerate(profiles) if p['kind']=='selected main'];mext=[i for i,p in enumerate(profiles) if p['kind']=='proposed main extension']
    current_ms=set().union(*(set(profiles[i]['modules']) for i in ordinary));current_nodes=set().union(*(seeds[i] for i in ordinary))
    matched_ms={mid[m] for t in policy['threads'] if t['id']!='T59' for m,e in memberships[t['id']].items() if e[0] in ('module subject rule','source declaration-name rule')}
    matched_nodes=set().union(*(module_nodes[i] for i in matched_ms))
    prior_ms={mid[m] for m in eligible if prior[m]};prior_nodes=set().union(*(module_nodes[i] for i in prior_ms))
    main_union=set().union(*(cones[i] for i in msel)); ext_union=set().union(*(cones[i] for i in mext))
    eligible_ids={mid[m] for m in eligible}; unclassified=eligible_ids-current_ms
    require(unclassified=={mid[m] for m in unassigned},'Unassigned scope mismatch')
    comparison=[]
    for row in csv.DictReader((ROOT/'RECOVERY_EVIDENCE/HOST_0200/ENDPOINTS.tsv').open(),delimiter='\t'):
        if row['scope']=='classical':comparison.append([row['declaration'],row['source'],row['axioms']])
    require(len(comparison)==78,'Comparison endpoint count changed')
    # Verify latest comparison sources from HOST_0200b and label scoped HOST_0200c separately.
    snap=load(ROOT/'RECOVERY_EVIDENCE/HOST_0200b/HOST_COMPARISON_SNAPSHOT.json')
    bridge=ROOT/'CONTINUUM_RESEARCH/MATHLIB_BRIDGE'
    for _,p,_ in comparison:require(sha(ROOT/p)==snap['comparison_sources'][Path(p).relative_to('CONTINUUM_RESEARCH/MATHLIB_BRIDGE').as_posix()],'Comparison source mismatch '+p)
    summary=dict(schema='cnna.current-thread-reconstruction.v1',baseline='HOST_0200c',input_sha256=bindings,narrative_nodes=N,narrative_theorems=sum(k=='thm' for k in kinds),eligible_modules=len(eligible),registered_modules=len(mods),historical_threads=len(reg['threads']),new_proposed_threads=2,branches=len(policy['subthreads']),disciplines=len(policy['discipline_labels']),prior_member_modules=len(prior_ms),prior_member_nodes=len(prior_nodes),matched_modules=len(matched_ms),matched_nodes=len(matched_nodes),current_member_modules=len(current_ms&eligible_ids),current_member_nodes=len(current_nodes),unassigned_modules=len(unclassified),unassigned_nodes=N-len(current_nodes),selected_main_union_nodes=len(main_union),expanded_main_union_nodes=len(ext_union),narrative_type_edges=sum(map(len,T)),narrative_value_edges=sum(map(len,V)),out_of_scope_or_reflexive_refs=dict(ignored),profiles=profiles,comparison_endpoints=len(comparison),classification_note='Candidate source-topic memberships; historical-only associations retained separately. No semantic approval or new kernel evidence.')
    # Small membership evidence table, full frontier list; no truncated result set.
    mr=['thread\tmodule\tpath\tassignment_basis\tmatched_pattern\tsource_head_examples\tprior_membership\n']
    for tid,entries in sorted(memberships.items()):
        for m,e in sorted(entries.items()):
            mr.append('\t'.join([tid,m,mods[m]['p'],e[0],e[1],'; '.join(f'{a}:{l}' for a,l in e[2]),str(tid in prior[m]).lower()])+'\n')
    fr=['thread\tdeclaration\tmodule\tV_maximal\tTV_maximal\tclass_review_flag\n']
    for k,p in enumerate(profiles):
        tv=set(tvf[k]);
        for i in vf[k]:fr.append(f"{p['id']}\t{names[i]}\t{modnames[owner[i]]}\ttrue\t{str(i in tv).lower()}\t{str(flags[i]).lower()}\n")
    # UI payload: all names, exact edges in narrative scope, all selections and frontiers, all candidate evidence.
    # Numeric ids avoid repeating long Lean names. Relative source links work in project tree.
    ui=dict(summary=summary,modules=[[m,mods[m]['p'],mods[m]['layer'],sorted(prior[m])] for m in modnames],nodes=[[n,owner[i],kinds[i],theorem_status[i],open_classes[i]] for i,n in enumerate(names)],T=T,V=V,selection=[sorted(x) for x in selections],vf=vf,tvf=tvf,relations=[[len(cones[i]&cones[j]) for j in msel] for i in range(len(profiles))],main_ids=[profiles[i]['id'] for i in msel],membership={tid:{str(mid[m]):[e[0],e[1],e[2]] for m,e in sorted(entries.items())} for tid,entries in sorted(memberships.items())},classdata=classdata,comparison=comparison)
    return summary,ui,''.join(mr),''.join(fr)

def report(s):
    def f(n):return f'{n:,}'
    p=lambda n:f'{100*n/s["narrative_nodes"]:.1f}%'
    L=['# Current thread reconstruction','', 'Generated from the current host-bound registry, registered source files and contracted kernel graph by [`reconstruct_threads.py`](../../tools/fadenkarte/reconstruct_threads.py). The editorial policy is explicit and revisable; membership is a navigation hypothesis, not a new proof or a canonicality assessment. The original 70 registry threads and historic review records are preserved unchanged. This projection supersedes the older membership snapshot **for current navigation only**.','', '## Coverage','', '| Scope | Modules | Narrative nodes |','|---|---:|---:|',f'| Historical membership | {f(s["prior_member_modules"])} | {f(s["prior_member_nodes"])} ({p(s["prior_member_nodes"])}) |',f'| Current subject/source-name matches | {f(s["matched_modules"])} | {f(s["matched_nodes"])} ({p(s["matched_nodes"])}) |',f'| Reconstructed candidates including inherited-only links | {f(s["current_member_modules"])} | {f(s["current_member_nodes"])} ({p(s["current_member_nodes"])}) |',f'| Still unassigned | {f(s["unassigned_modules"])} | {f(s["unassigned_nodes"])} ({p(s["unassigned_nodes"])}) |','',f'Of {f(s["registered_modules"])} registered native modules, {f(s["eligible_modules"])} lie outside Verification/Pending. The graph contains {f(s["narrative_nodes"])} narrative nodes. T59 is separately marked infrastructure; the narrative graph excludes Verification and Pending. The historical classification is retained as historical, not re-approved.','', '## Ordinary threads and proposed extensions','', '| ID | Subject | Old modules | Current modules¹ | New links | V maxima | T/V maxima |','|---|---|---:|---:|---:|---:|---:|']
    for x in s['profiles']:
        if x['kind'] in ('ordinary','proposed ordinary'):
            L.append(f'| {x["id"]} | {x["title"]} | {x["previous_modules"]} | {len(x["modules"])} | {x["added_modules"]} | {x["v_frontier"]} | {x["tv_frontier"]} |')
    L+=['','¹ T59 includes infrastructure outside the narrative graph. Counts overlap. T71 and T72 are proposed additional ordinary threads: exact-to-continuum dynamics and constructive control. They are subject-based extensions, not new release numbers. Their links can be accepted, refined, merged or rejected after mathematical review.','', '## Main threads: retained positive routes versus expanded candidates','', '| ID | Subject | Selected theorems | Relative T/V maxima | Support nodes |','|---|---|---:|---:|---:|']
    for x in s['profiles']:
        if x['kind'] in ('selected main','proposed main extension'):
            L.append(f'| {x["id"]} | {x["title"]} | {f(x["selection"])} | {f(x["tv_frontier"])} | {f(x["support_nodes"])} |')
    L+=['',f'The three retained selected cones still cover {f(s["selected_main_union_nodes"])} nodes. Expanded candidate cones cover {f(s["expanded_main_union_nodes"])} nodes; they are not promoted to reviewed main targets. The native graph and all theorem/axiom statuses remain unchanged. The separate classical comparison view lists the 78 scoped-replayed endpoints without inventing native graph edges.','', '## Disciplines and branches','', '| ID | Subject | Modules | T/V maxima |','|---|---|---:|---:|']
    for x in s['profiles']:
        if x['kind'] in ('discipline','branch'):
            L.append(f'| {x["id"]} | {x["title"]} | {len(x["modules"])} | {x["tv_frontier"]} |')
    L+=['','## Inspection','', 'Open the [interactive explorer](../../docs/THREAD_EXPLORER.html) for every theorem frontier, full candidate memberships, direct premise class flags and graph paths. [Membership evidence](MEMBERSHIPS.tsv) contains the actual matched subject rule or source declaration names, and distinguishes prior-only links. [Frontiers](FRONTIERS.tsv) contains every V maximum and marks T/V maxima. [Summary](SUMMARY.json) contains exact counts and input hashes. See the [thread-map guide](../../docs/THREAD_MAP.md) for reproduction and interpretation.','', 'A maximum is relative to the selected theorem set and reachability in the induced narrative DAG, not to an induced subgraph of a thread. Paths through excluded Verification/Pending nodes are not contracted. Both V-only and combined T/V reachability are checked independently for maximality and coverage. No semantic closure, unconditional availability of premises or mathematical novelty follows from the ranking.','']
    return '\n'.join(L)

def main():
    a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--write',action='store_true');g.add_argument('--check',action='store_true');g.add_argument('--json',action='store_true');args=a.parse_args()
    s,d,m,f=calculate(); content=jdump(d).replace('</','<\\/')
    html=TEMPLATE.read_text(encoding='utf-8').replace('/*__CNNA_DATA__*/',content)
    files={OUT/'SUMMARY.json':json.dumps(s,ensure_ascii=False,sort_keys=True,indent=2)+'\n',OUT/'MEMBERSHIPS.tsv':m,OUT/'FRONTIERS.tsv':f,OUT/'README.md':report(s),EXPLORER:html}
    if args.json:print(json.dumps(s,indent=2));return
    for p,v in files.items():
        if args.write:p.parent.mkdir(parents=True,exist_ok=True);p.write_text(v,encoding='utf-8')
        else:require(p.read_bytes()==v.encode('utf-8'),'Stale generated file '+str(p))
    print(f'PASS {len(s["profiles"])} profiles; {s["current_member_nodes"]}/{s["narrative_nodes"]} candidate member nodes; {s["unassigned_modules"]} unassigned modules; exact V/T+V maximality and coverage; 78 separate comparison endpoints')
if __name__=='__main__':main()
