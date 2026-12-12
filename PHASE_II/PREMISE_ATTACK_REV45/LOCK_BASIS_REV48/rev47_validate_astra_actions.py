#!/usr/bin/env python3
"""Gate an explicit Astra action manifest. No claim to natural-language semantic verification."""
import json,sys
from pathlib import Path
BASE=Path(__file__).resolve().parent
SCOPE=json.loads((BASE/'ASTRA_PREMISE_SCOPE.json').read_text())
assert SCOPE['schema']=='cnna.astra-premise-scope.v2'
HEADS=set(SCOPE['occurrence_discharge']['eligible_heads'])
LOCKED_GLOBAL=set(SCOPE['global_derivation']['direct_project_heads'])|set(SCOPE['global_derivation']['blocked_by_proven_witness_heads'])
WITNESS_NAMES={w['theorem'] for w in SCOPE['certified_implication_witnesses']}|set(SCOPE['certified_closed_corollaries_staged'])
REVIEW={'audit_todo','report_existing_proof','report_inconsistency'}
KINDS=REVIEW|{'explore_relation','attempt_local_discharge','attempt_global_derivation'}

def validate(data):
    assert data.get('schema')=='cnna.astra-actions.v2','use v2 research-action schema'
    actions=data.get('actions')
    assert isinstance(actions,list),'actions must be a list'
    for i,x in enumerate(actions):
        assert isinstance(x,dict),('malformed action',i)
        head=x.get('premise_head');kind=x.get('kind')
        assert head in HEADS,('head not in 47 registered classes; manual review required',i,head)
        assert kind in KINDS,('unsupported action kind',i,kind)
        assert isinstance(x.get('source_declaration'),str) and x['source_declaration'].strip(),('source not declared',i)
        # project id is derived from proof witness/direct membership, not user-declared as proof.
        assert 'project_id' not in x,('do not self-classify project; scope determines it',i)
        if kind=='attempt_global_derivation':
            assert head not in LOCKED_GLOBAL,('global derivation blocked by direct or implied future project',i,head)
        elif kind=='explore_relation':
            assert head not in LOCKED_GLOBAL,('protected global principle: only review or concrete local discharge',i,head)
        elif kind=='attempt_local_discharge':
            target=x.get('target_declaration','')
            assert isinstance(target,str) and target.strip() and '.' in target,('missing fully qualified target theorem',i)
            assert target not in WITNESS_NAMES,('target is itself a strength-implication witness; cannot reclassify its global proof as local discharge',i,target)
            scope=x.get('local_scope','')
            assert isinstance(scope,str) and len(scope.strip())>=20,('missing precise local scope',i)
            rep=x.get('replacement_inputs')
            assert isinstance(rep,list) and rep and all(isinstance(v,str) and v.strip() for v in rep),('explicit replacement inputs required',i)
            assert x.get('result_claim') in ('conditional_same_scope','weaker_assumptions_only'),('no global conclusion permitted in local discharge',i)
            assert x.get('review_status')=='requires_semantic_review',('local action is never automatically approved',i)
        else:
            assert kind in REVIEW
    return True

if __name__=='__main__':
    assert len(sys.argv)==2,'usage: validate_astra_actions.py ACTIONS.json'
    validate(json.loads(Path(sys.argv[1]).read_text()))
    print('PASS Rev46 Astra action manifest: global D protected; local V scoped')
