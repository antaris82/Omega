#!/usr/bin/env python3
import hashlib,json,csv,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
r=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
a=json.loads((HERE/'NONCANONICAL_47.json').read_text())
b=json.loads((HERE/'UNRESOLVED_26.json').read_text())
f=json.loads((HERE/'FUTURE_PROJECTS.json').read_text())
p=json.loads((HERE/'ASTRA_PREMISE_SCOPE.json').read_text())
assert len(a)==47 and len(b)==26
assert len({x['head'] for x in a})==47 and len({x['head'] for x in b})==26
assert {x['head'] for x in a}=={k for k,v in r['praemissen_klassen'].items() if v['kanonizitaet']=='nicht_kanonisch'}
assert {x['head'] for x in b}=={k for k,v in r['praemissen_klassen'].items() if v['kanonizitaet']=='ungeklaert'}
for x in a+b:
    path=x.get('source_path')
    if path:
        loc=ROOT/path
        assert loc.is_file(),(x['head'],path)
        assert hashlib.sha256(loc.read_bytes()).hexdigest()==x['source_sha256'],x['head']
        if x in a and x.get('source_line'):
            lines=loc.read_text().splitlines()
            ln=int(x['source_line'])
            assert 1<=ln<=len(lines),('bad source line',x['head'])
            assert x['head'].rsplit('.',1)[-1] in lines[ln-1],('wrong source declaration line',x['head'])
# Rev47: transitive witness graph is explicit and the scope is recorded for every step.
from collections import defaultdict,deque
direct={x['head']:x['project'] for x in p['direct_future_project_heads']}
assert len(direct)==10
witnesses=p['certified_implication_witnesses']
assert len(witnesses)==26 and len({w['id'] for w in witnesses})==26
edges=defaultdict(list)
for w in witnesses:
    assert w['source_head'] in {x['head'] for x in a}
    assert w['target_head'] in {x['head'] for x in a}
    assert w['scope_condition'].strip()
    assert w['project'] in set(f)
    loc=ROOT/w['source_path']
    assert loc.is_file() and hashlib.sha256(loc.read_bytes()).hexdigest()==w['source_sha256']
    assert w['theorem'].split('.')[-1] in loc.read_text().splitlines()[w['source_line']-1]
    edges[w['source_head']].append(w)
for k in edges:edges[k].sort(key=lambda w:w['id'])
def path_to_direct(head):
    seen={head};queue=deque([(head,[])])
    while queue:
        v,path=queue.popleft()
        if v in direct:return path,direct[v],v
        for w in edges[v]:
            to=w['target_head']
            if to not in seen:
                seen.add(to);queue.append((to,path+[w]))
    return None,None,None
blocked=set();unblocked=set()
for x in a:
    h=x['head'];d=x['global_derivation'];path,project,terminal=path_to_direct(h)
    if h in direct:
        assert d['status']=='deferred_future_project' and x['future_research_project']==direct[h]
    elif path is not None:
        blocked.add(h)
        assert d['status']=='deferred_by_proven_implication'
        assert d['projects']==[project]
        assert d['witness_ids']==[w['id'] for w in path]
        assert not x['future_research_project']
        desc=p['global_derivation']['witness_paths_to_direct_projects'][h]
        assert desc['witness_chain']==d['witness_ids']
        assert desc['path_heads']==[h]+[w['target_head'] for w in path]
        assert desc['scope_conditions']==[w['scope_condition'] for w in path]
        assert desc['terminal_protected_head']==terminal
    else:
        unblocked.add(h)
        assert d['status']=='not_blocked_by_current_witness_graph'
        assert not x['future_research_project']
    assert x['occurrence_discharge']['status']=='active'
assert len(blocked)==22 and len(unblocked)==15
assert set(p['global_derivation']['blocked_by_proven_witness_heads'])==blocked
assert set(p['global_derivation']['not_blocked_by_this_evidence'])==unblocked
assert p['global_derivation']['blocked_count']==32
assert len(p['certified_closed_corollaries_staged'])==8
stage=HERE/'STAGED_G773'
assert (stage/'G773TransitiveLockWitnesses.lean').is_file()
assert 'import LocalStar.L2Codes' in (stage/'G773TransitiveLockWitnesses.lean').read_text().splitlines()
assert 'import LocalStar.L2Codes' in (stage/'L2CodesImportProbe.lean').read_text().splitlines()
assert (ROOT/'LocalStars/Completions/LocalStar/L2Codes.lean').is_file()
assert p['schema']=='cnna.astra-premise-scope.v2'
for x in b:
    assert not x['future_project'],x['head']
assert set(p['future_projects'])==set(f)
assert {x['head'] for x in p['direct_future_project_heads']}==set(direct)
assert len(a)==47
assert not p['astra_ready']
assert len([x for x in b if x['review_rule']=='P-VAK'])==19
assert len([x for x in b if x['review_rule']=='P-GESCHL'])==7
assert len([x for x in b if x['disposition']=='relative_nonempty_hostconfirmed'])==12
assert len([x for x in b if x['disposition']=='new_kernel_candidate'])==3
# Historical contract must not silently grant Astra permission.
contract=json.loads((ROOT/'PHASE_II/KNOWLEDGE_BASE_REV43/ASTRA_OUTPUT_CONTRACT.json').read_text())
assert contract['protected_future_premise_policy']=='PHASE_II/PREMISE_ATTACK_REV45/ASTRA_PREMISE_SCOPE.json'
assert contract['ready']==False
print('PASS 47 D/V heads, 26 unresolved, 10 direct + 22 implied locks, 26 witness hashes, scoped transitive chains and L2Codes imports')
