#!/usr/bin/env python3
"""Fail-closed H-HILBERT: one current host kernel T/V graph, no historical snapshots."""
from pathlib import Path
from collections import deque,defaultdict
import json,csv,hashlib,subprocess,sys
H=Path(__file__).resolve().parent
ROOT=H.parents[1]
K=H/'CURRENT_KERNEL'
C=H/'R218_SOURCE_CURRENT'

def sha(b):return hashlib.sha256(b).hexdigest()

def validate():
    meta=json.loads((H/'HAUPTFADEN_HILBERT.json').read_text())
    reg=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
    prov=json.loads((K/'PROVENANCE.json').read_text())
    status=json.loads((C/'R218_SOURCE_STATUS.json').read_text())
    assert meta['id']=='H-HILBERT' and meta['current_kernel_graph']=='CURRENT_KERNEL/graph.tsv'
    assert reg['research_r79_hilbert_mainthread']['current_kernel_export'].endswith('/CURRENT_KERNEL/graph.tsv')
    assert status['R218_KERNEL_TV_GRAPH_EXPORTED'] is True
    assert prov['data_kind']=='CURRENT_KERNEL_TV_FROM_HOST_ENVIRONMENT'
    assert prov['source_archive_sha256'] and prov['targeted_graph_sha256']
    required=set(status['consolidated_modules_from_R81'])
    with (C/'R218_ALL_MODULES.tsv').open() as f:
        mods_r218={r['module'] for r in csv.DictReader(f,delimiter='\t')}
    assert len(mods_r218)==1556 and len(required)==10
    # R253: aktueller Graph umfasst das vollständige aktuelle Modulinventar; R218-Liste bleibt historische Teilmenge.
    with (ROOT/'tools/export/PROJECT_MODULES.tsv').open() as f:
        mods={r['module'] for r in csv.DictReader(f,delimiter='\t')}
    assert mods_r218<=mods
    g=K/'graph.tsv'; assert g.is_file(), 'current graph missing'
    assert sha(g.read_bytes())==prov['merged_graph_sha256'], 'stale or changed current kernel export'
    N={};adj=defaultdict(list);counts={'N':0,'T':0,'V':0};dep_modules=set()
    with g.open(encoding='utf8') as f:
        for lineno,line in enumerate(f,1):
            fields=line.rstrip('\n').split('\t');key=fields[0]
            assert key in counts,(lineno,key)
            counts[key]+=1
            if key=='N':
                assert len(fields)==5,lineno
                _,name,mod,kind,flag=fields
                assert name not in N,('duplicate kernel declaration',name)
                assert mod in mods,(name,'unknown module',mod)
                assert flag in ('0','1'),(name,flag)
                N[name]=(mod,kind,flag);dep_modules.add(mod)
            else:
                assert len(fields)==3 and fields[1] and fields[2],lineno
                adj[fields[1]].append((key,fields[2]))
    assert len(N)==prov['node_count']==meta['current_kernel_decl_count']
    assert counts['T']==prov['kernel_T_edges']==meta['kernel_T_edges'] and counts['V']==prov['kernel_V_edges']==meta['kernel_V_edges']
    assert required<=dep_modules,('missing consolidated modules in kernel graph',required-dep_modules)
    assert set(adj)<=set(N),('invalid source declaration',list(set(adj)-set(N))[:5])
    root=prov['target'];assert root=='LocalStar.Rootless.r96E_P55' and root in N
    def bfs(onlyV=False):
        Q=deque([root]);back={root:None}
        while Q:
            name=Q.popleft()
            for k,t in adj.get(name,[]):
                if onlyV and k!='V':continue
                if t not in back:
                    back[t]=(name,k);Q.append(t)
        return back
    back=bfs();backV=bfs(True)
    assert len(back)==prov['p55_cone_nodes_including_external']==3234,('P55 cone shape changed',len(back))
    change=prov['p55_dependency_change_3_0020']
    assert change['previous_total']==3238 and change['current_total']==len(back)
    assert set(change['removed_external'])=={'if_pos','if_neg','dif_pos','dif_neg'} and not set(change['removed_external'])&back.keys()
    assert not change['added'] and sum(n in N for n in back)==change['internal_before']==change['internal_after']==3016
    # Actual proof-body V edges: no source imports, comments, type edges, or lexical inference.
    targets={
        'G464':['LocalStar.Rootless.omegaHaarSeriesSpectral_vanish'],
        'G449':['LocalStar.Rootless.omegaHaarWeightedPair_block_test',
                'LocalStar.Rootless.omegaHaarFiniteEnergyPair_block_test'],
        'G575':['LocalStar.Rootless.omegaHaarBinarySpectralVector_nonzero'],
    }
    for label,names in targets.items():
        for n in names:
            assert n in backV and n in N,(label,'no V proof path',n)
            assert ('G'+label[1:]) in N[n][0],(label,'wrong source module',N[n])
    def witness(n):
        edges=[]
        while backV[n] is not None:
            a,k=backV[n];edges.append({'from':a,'relation':k,'to':n});n=a
        return list(reversed(edges))
    proof_paths={n:witness(n) for ls in targets.values() for n in ls}
    witness_file=K/'P55_V_PROOF_WITNESSES.json'
    if witness_file.is_file():
        recorded=json.loads(witness_file.read_text())
        assert recorded['target']==root and recorded['kind']=='EXACT_LEAN_KERNEL_V_ONLY_WITNESS_PATHS'
        assert recorded['paths']==proof_paths,'stale proof-path witnesses'
    # Ensure that a dependency in boundary register is not merely mentioned in a note.
    with (H/'GRENZEN_UND_VORAUSSETZUNGEN.tsv').open() as f:
        limits={r['id']:r for r in csv.DictReader(f,delimiter='\t')}
    p55=limits['H-B19'];assert p55['status']=='HOST_CHECKED_R218_P55_CLOSED_633_JOBS_41_AXIOMS'
    for mod in ['ConsolidatedR96.P55Closed','Rootless_Global.G464HaarSeriesFormWitness','Rootless_Global.G449FiniteHaarEnergyOperator']:
        assert mod in p55['modules'].split('; '),(mod,'missing boundary dependency')
        assert mod in dep_modules,(mod,'not in current kernel graph')
    # Check the current host evidence + lexical/module graph with its own independent validator.
    subprocess.run([sys.executable,'-B',str(C/'verify_r218_current.py')],check=True)
    print('PASS H-HILBERT CURRENT HOST KERNEL:',len(N),'declarations',counts['T'],'T',counts['V'],'V',len(back),'P55 reachable incl external;',sum(n in N for n in back),'internal; V proof paths G464/G449/G575 verified')
    return {'N':len(N),'T':counts['T'],'V':counts['V'],'cone':len(back),'internal_cone':sum(n in N for n in back),'paths':proof_paths}
if __name__=='__main__':validate()
