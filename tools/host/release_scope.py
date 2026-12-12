#!/usr/bin/env python3
import argparse,csv,json,re,collections
from pathlib import Path
from plan_incremental import ROOT,inventory,emit,sha,require

def expected():
    _,_,mods=inventory(ROOT); scope={m for m in mods if m.startswith('Phase3_')}
    result={}
    for m in sorted(scope):
        f=ROOT/mods[m]['source']; idx=f.parent/'CANDIDATE_INDEX.tsv'
        require(idx.is_file(),f'Missing public declaration index: {m}')
        rows=[r for r in csv.DictReader(idx.open(),delimiter='\t') if r['file']==f.name]
        require(bool(rows),f'Empty public declaration index: {m}')
        for r in rows:
            require(r['sha256']==sha(f),f'Stale public declaration index: {m}')
            line=f.read_text().splitlines()[int(r['line'])-1]; kind=re.match(r'(theorem|def|abbrev|structure|inductive)\s+'+re.escape(r['declaration'].split('.')[-1])+r'(?=\s|:|\(|$)',line)
            require(kind is not None,f'Wrong declaration index: {m}')
            n=r['declaration']; require(n not in result,f'Duplicate declaration: {n}');result[n]=(m,{'theorem':'theorem','def':'def','abbrev':'def','structure':'inductive','inductive':'inductive'}[kind[1]])
    require(bool(result),'No Phase III public declarations')
    return sorted(scope),result

a=argparse.ArgumentParser();a.add_argument('mode',choices=['prepare','environment','graph']);a.add_argument('path',type=Path);args=a.parse_args();mods,exp=expected()
if args.mode=='prepare':
    emit(ROOT,args.path,{'baseline':'full release','changed':mods,'affected':mods,'math_audit':mods,'optional_libraries':[]})
    print(f'Prepared full Phase III audit: {len(mods)} modules, {len(exp)} public declarations')
else:
    found={};nodes=set();edges=collections.defaultdict(set)
    for l in args.path.open():
        f=l.rstrip('\n').split('\t')
        if args.mode=='graph':
            require(f[0] in ('N','T','V'),'Bad graph record')
            if f[0]=='N':
                require(len(f)==5 and f[1] not in nodes,'Bad/duplicate graph node');nodes.add(f[1])
            else:
                require(len(f)==3,'Bad graph edge');edges[f[1]].add(f[2])
        if args.mode=='environment' and f[0]=='C' and f[1] in exp:
            require(f[1] not in found,'Duplicate exported declaration');found[f[1]]=(f[3],f[2])
        elif args.mode=='graph' and f[0]=='N' and f[1] in exp:
            require(f[1] not in found,'Duplicate graph declaration');found[f[1]]=(f[2],{'thm':'theorem','ind':'inductive'}.get(f[3],f[3]))
    require(found==exp,'Missing or wrong public declarations: '+str([(n,v,found.get(n)) for n,v in exp.items() if found.get(n)!=v][:10]))
    if args.mode=='graph':
        require(set(edges)<=nodes,'Graph source outside exported nodes')
        # At most two distinct starting witnesses per reachable node suffice:
        # a target is covered iff a different target reaches it.
        witnesses=collections.defaultdict(set)
        todo=collections.deque()
        for n in exp:
            witnesses[n].add(n);todo.append((n,n))
        while todo:
            n,root=todo.popleft()
            for d in edges.get(n,()):
                ws=witnesses[d]
                if root in ws or len(ws)>=2:continue
                ws.add(root);todo.append((d,root))
        covered={n for n in exp if witnesses[n]-{n}}
        maxima=set(exp)-covered
        out=args.path.parent/'PHASE3_ENDPOINT_PROPOSAL.tsv'
        out.write_text('declaration\tmodule\tstatus\n'+''.join(f'{n}\t{exp[n][0]}\tactual_graph_relative_maximum_not_semantic_endpoint\n' for n in sorted(maxima)))
    print(f'PASS full {args.mode} Phase III coverage: {len(exp)} public declarations, {len(mods)} modules')
