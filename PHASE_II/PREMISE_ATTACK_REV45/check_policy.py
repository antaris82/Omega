#!/usr/bin/env python3
"""Rev48 static policy/data-source validation; not a Lean kernel or model test."""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[2]
P=Path(__file__).resolve().parent
r=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
a=json.loads((P/'NONCANONICAL_47.json').read_text())
b=json.loads((P/'UNRESOLVED_26.json').read_text())
policy=json.loads((P/'ASTRA_PREMISE_SCOPE.json').read_text())
future=json.loads((P/'FUTURE_PROJECTS.json').read_text())
basis=json.loads((P/'LOCK_BASIS_REV48/BASIS_REDUCTION.json').read_text())
assert policy['schema']=='cnna.astra-premise-scope.v3'
assert len(a)==47 and len(b)==26
assert {x['head'] for x in a}=={k for k,v in r['praemissen_klassen'].items() if v['kanonizitaet']=='nicht_kanonisch'}
assert {x['head'] for x in b}=={k for k,v in r['praemissen_klassen'].items() if v['kanonizitaet']=='ungeklaert'}
assert len([x for x in b if x['review_rule']=='P-VAK'])==19
assert len([x for x in b if x['review_rule']=='P-GESCHL'])==7
assert len({x['head'] for x in a})==47
for x in a+b:
    src=x.get('source_path')
    if src:
        q=ROOT/src
        assert q.is_file() and hashlib.sha256(q.read_bytes()).hexdigest()==x['source_sha256'],('stale source hash',x['head'])
        if x in a and x.get('source_line'):
            lines=q.read_text().splitlines();i=int(x['source_line'])
            assert x['head'].split('.')[-1] in lines[i-1],('wrong source line',x['head'])
for x in a:
    assert x['global_derivation']['status']=='research_allowed'
    assert x['occurrence_discharge']['status']=='active'
    assert x['astra_permission']=='research_and_recommendation_allowed'
assert set(policy['future_projects'])==set(future)
assert len(policy['direct_future_project_heads'])==10
assert len(policy['certified_implication_witnesses'])==26
assert len({w['id'] for w in policy['certified_implication_witnesses']})==26
for w in policy['certified_implication_witnesses']:
    q=ROOT/w['source_path'];lines=q.read_text().splitlines()
    assert hashlib.sha256(q.read_bytes()).hexdigest()==w['source_sha256'],w['id']
    assert w['theorem'].split('.')[-1] in lines[w['source_line']-1],w['id']
    assert w['scope_condition'].strip(),w['id']
hist=policy['historical_strength_classification']
assert len(hist['former_direct_project_heads'])==10
assert len(hist['former_indirect_project_heads'])==22
assert len(hist['other_heads_not_reached_in_recorded_graph'])==15
assert set(hist['former_direct_project_heads'])|set(hist['former_indirect_project_heads'])|set(hist['other_heads_not_reached_in_recorded_graph'])=={x['head'] for x in a}
assert policy['global_derivation']['permission']=='allowed_for_all_registered_heads'
assert len(basis['existing_lean_basis'])==6
for entry in basis['existing_lean_basis']:
    q=ROOT/entry['source_path'];lines=q.read_text().splitlines()
    assert hashlib.sha256(q.read_bytes()).hexdigest()==entry['sha256']
    assert entry['declaration'].split('.')[-1] in lines[entry['source_line']-1]
    assert r['satzindex'][entry['declaration']]['typ']==entry['type']
assert hashlib.sha256((ROOT/basis['stage_G774']['path']).read_bytes()).hexdigest()==basis['stage_G774']['sha256']
assert 'import Rootless_Global.G765PresentationBoundaries' in (ROOT/basis['stage_G774']['path']).read_text().splitlines()
assert 'import Rootless_Global.G760SigmaOneComprehension' in (ROOT/basis['stage_G774']['path']).read_text().splitlines()
assert policy['astra_ready'] is False
c=json.loads((ROOT/'PHASE_II/KNOWLEDGE_BASE_REV43/ASTRA_OUTPUT_CONTRACT.json').read_text())
assert c['ready']==False
assert any('former Future Research protection is now a review priority only' in s for s in c['requirements'])
print('PASS Rev48: 47+26, 26 witness source digests, 6 G774 dependency anchors, 10+22+15 historical scope; research freedom; NOT_READY')
