#!/usr/bin/env python3
"""Independent fail-closed cross-environment declaration identity and owner verifier.

All three projections are emitted by independently executed Lean readers; their
name/type/value hashes, not merely their dependency sets, must coincide with
ExportDeps_All's raw environment records. A generated congruence lemma gets NO
special whitelist: an owner mismatch fails for any retained graph node.
"""
from pathlib import Path
import re,sys

def identities(filename,fields):
    result={}
    with filename.open(encoding='utf-8') as stream:
        for k,line in enumerate(stream,1):
            parts=line.rstrip('\n').split('\t')
            if len(parts)!=fields:raise AssertionError(('malformed identity',str(filename),k,len(parts)))
            if parts[0] in result:raise AssertionError(('duplicate declaration',str(filename),parts[0]))
            result[parts[0]]=tuple(parts[1:])
    assert result,('empty identity export',str(filename))
    return result

def run(out, min_raw=25000, min_nodes=25000):
    out=Path(out)
    ext=out/'formal_extract'
    raw={}
    with (out/'environment_export.log').open(encoding='utf-8') as stream:
        for k,line in enumerate(stream,1):
            p=line.rstrip('\n').split('\t')
            if not p or p[0]!='C':continue
            assert len(p)==12,('malformed raw environment record',k,len(p))
            # raw: name, kind, module, isInternal, universe, typeHash, valueHash
            assert p[1] not in raw,('duplicate raw name',p[1])
            raw[p[1]]=(p[2],p[3],p[6],p[7])
    assert len(raw)>=min_raw,'environment export unexpectedly short'
    nodes={}
    with (ext/'graph.tsv').open(encoding='utf-8') as stream:
        for line in stream:
            p=line.rstrip('\n').split('\t')
            if p[0]=='N':
                assert len(p)==5 and p[1] not in nodes
                nodes[p[1]]=(p[3],p[2])
    assert len(nodes)>=min_nodes,'graph unexpectedly short'
    graph=identities(ext/'declaration_identity.tsv',5)
    binder=identities(ext/'binder_identity.tsv',4)
    theorem=identities(out/'theorem_identity.tsv',4)
    assert set(graph)==set(nodes),('graph identity mismatch',len(set(graph)-set(nodes)),len(set(nodes)-set(graph)))
    non_theorems=set()
    kinds={'thm':'theorem','ind':'inductive'}
    def compare(name,kind,owner,th,vh,view):
        assert name in raw,('name absent from raw environment',view,name)
        rk,ro,rt,rv=raw[name]
        assert kind==rk,('declaration kind conflict',view,name,kind,rk)
        assert th==rt and vh==rv,('declaration TYPE/VALUE HASH CONFLICT',view,name,th,rt,vh,rv)
        assert owner==ro,('declaration MODULE CONFLICT',view,name,owner,ro)
    for name,(kind,owner,th,vh) in graph.items():
        assert (kind,owner)==nodes[name],('graph identity vs graph node',name)
        compare(name,kinds.get(kind,kind),owner,th,vh,'graph')
        if kind!='thm':non_theorems.add(name)
    graph_thms=set(graph)-non_theorems
    assert set(theorem)==graph_thms,('full theorem identity graph coverage',len(graph_thms),len(theorem))
    for name,(owner,th,vh) in theorem.items():
        compare(name,'theorem',owner,th,vh,'fulltypes')
        assert graph[name][1:]==(owner,th,vh),('fulltypes vs graph',name)
    assert set(binder)&set(graph)==graph_thms,('binder theorem identity missing/extra',len(graph_thms-(set(binder)&set(graph))),len((set(binder)&set(graph))-graph_thms))
    orphan=set(binder)-set(graph)
    # An explicitly excluded automatic eq_N binder may be present in Klass but
    # is not a retained theorem in the graph. A non-generated one is an error.
    auto=re.compile(r'\.eq_(?:[0-9]+|def)$')
    assert all(auto.search(n) for n in orphan),('non-generated binder identities not in graph',sorted(n for n in orphan if not auto.search(n))[:20])
    for name,(owner,th,vh) in binder.items():
        if name in graph:
            compare(name,'theorem',owner,th,vh,'binder')
            assert graph[name][1:]==(owner,th,vh),('binder vs graph identity',name)
        else:
            # Generated equation-lemma attribution may vary: these are
            # *excluded* from the graph, but their hashes must still agree.
            assert name in raw,('generated lemma absent',name)
            rk,ro,rt,rv=raw[name]
            assert rk=='theorem' and (th,vh)==(rt,rv),('generated lemma TYPE/VALUE conflict',name)
    print('PASS independent declaration owner+typeHash+valueHash identity:',len(graph),'projected declarations,',len(theorem),'theorems,',len(binder),'binder declaration records;',len(orphan),'excluded equation lemmas')
    return len(graph)

if __name__=='__main__':
    assert len(sys.argv)==2,'usage: check_declaration_identity.py /absolute/path/to/output'
    run(sys.argv[1])
