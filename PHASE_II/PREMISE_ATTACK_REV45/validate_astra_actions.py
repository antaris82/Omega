#!/usr/bin/env python3
"""Rev48 Astra action proposal validator (scope and provenance, NOT theorem proof)."""
import json,sys
from pathlib import Path
P=Path(__file__).resolve().parent
SCOPE=json.loads((P/'ASTRA_PREMISE_SCOPE.json').read_text())
assert SCOPE['schema']=='cnna.astra-premise-scope.v3'
HEADS=set(SCOPE['occurrence_discharge']['eligible_heads'])
PRIORITY=set(SCOPE['historical_strength_classification']['former_direct_project_heads'])|set(SCOPE['historical_strength_classification']['former_indirect_project_heads'])
WITNESS_NAMES={w['theorem'] for w in SCOPE['certified_implication_witnesses']}|set(SCOPE['certified_closed_corollaries_staged'])|{'LocalStar.Rootless.r46LPO_UBC_iff_sigmaOne_decPres','LocalStar.Rootless.r46ComparisonChoice_iff_positiveTrace'}
KINDS=set(SCOPE['allowed_kinds'])

def validate(data):
    assert data.get('schema')=='cnna.astra-actions.v3','obsolete or wrong action schema'
    assert isinstance(data.get('actions'),list),'missing actions'
    for i,a in enumerate(data['actions']):
        assert isinstance(a,dict),('action is not a record',i)
        head=a.get('premise_head');kind=a.get('kind')
        assert head in HEADS,('unregistered premise head',i,head)
        assert kind in KINDS,('unrecognized research action',i,kind)
        assert isinstance(a.get('source_declaration'),str) and a['source_declaration'].strip(),('missing exact source',i)
        assert 'project_id' not in a,('project linkage must be calculated from provenance, not self-declared',i)
        if kind=='attempt_local_discharge':
            target=a.get('target_declaration')
            assert isinstance(target,str) and '.' in target and target.strip(),('require exact local target theorem',i)
            assert target not in WITNESS_NAMES,('strength implication witness cannot be relabeled as local relief',i)
            assert isinstance(a.get('local_scope'),str) and len(a['local_scope'].strip())>=20,('missing actual scope',i)
            r=a.get('replacement_inputs')
            assert isinstance(r,list) and len(r)>0 and all(isinstance(v,str) and v.strip() for v in r),('missing replacement inputs',i)
            assert a.get('result_claim') in ('conditional_same_scope','weaker_assumptions_only'),('forbid fake local unconditional global principle',i)
            assert a.get('review_status')=='requires_semantic_review',('local relief cannot be automatically certified',i)
        elif kind in {'recommend_reopen_future','recommend_defer_future','recommend_merge_dossiers'}:
            assert isinstance(a.get('decision_reason'),str) and len(a['decision_reason'].strip())>=20,('missing research priority rationale',i)
            assert isinstance(a.get('candidate_dossier'),str) and a['candidate_dossier'] in SCOPE['future_projects'],('unrecognized future dossier',i)
        # Global and cross-thread exploration, including all former protected heads, now permitted.
    return True

if __name__=='__main__':
    assert len(sys.argv)==2,'usage: validate_astra_actions.py ACTIONS.json'
    validate(json.loads(Path(sys.argv[1]).read_text()))
    print('PASS Astra v3 research freedom with source/scope validation (not a kernel proof)')
