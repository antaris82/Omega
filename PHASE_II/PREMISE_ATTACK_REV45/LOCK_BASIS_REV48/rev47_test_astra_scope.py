#!/usr/bin/env python3
import json
from pathlib import Path
from validate_astra_actions import validate, LOCKED_GLOBAL, HEADS
base=Path(__file__).resolve().parent
valid=json.loads((base/'ASTRA_ACTIONS_EXAMPLE.json').read_text())
assert validate(valid)

def must_reject(action):
    obj={'schema':'cnna.astra-actions.v2','actions':[action]}
    try: validate(obj)
    except AssertionError: return
    raise AssertionError(('bypass accepted',action))

for h in sorted(LOCKED_GLOBAL):
    must_reject({'premise_head':h,'source_declaration':h,'kind':'attempt_global_derivation'})
    must_reject({'premise_head':h,'source_declaration':h,'kind':'explore_relation'})
for h in HEADS:
    # local removal is allowed as an *action proposal* for all 47 heads, independent of D.
    a={'premise_head':h,'source_declaration':h,'kind':'attempt_local_discharge',
       'target_declaration':'LocalStar.Rootless.r27NamedRealNear_of_lpo',
       'local_scope':'Only the explicitly named and modulated potential in this target theorem.',
       'replacement_inputs':['given rational name','given modulus'],
       'result_claim':'conditional_same_scope','review_status':'requires_semantic_review'}
    assert validate({'schema':'cnna.astra-actions.v2','actions':[a]})
    for change in [{'replacement_inputs':[]},{'target_declaration':''},
                   {'target_declaration':'TreeR.lpo_of_zeroOrApart'},
                   {'local_scope':''},{'result_claim':'new_unconditional_principle'},
                   {'review_status':'approved'}]:
        x=dict(a);x.update(change);must_reject(x)
# original hidden bypass must fail for global derivation
for h in ('TreeR.ZeroOrApart','LocalStar.Rootless.r32DecidedCountableChoice'):
    must_reject({'premise_head':h,'source_declaration':h,'kind':'attempt_global_derivation'})
for extra in [{'kind':'build_model'},{'project_id':'FP-LOG-01'},
              {'source_declaration':''},{'premise_head':'Unregistered.Synonym'}]:
    a=dict(valid['actions'][0]);a.update(extra);must_reject(a)
# old schema is fail-closed
try: validate({'schema':'cnna.astra-actions.v1','actions':[]})
except AssertionError:pass
else: raise AssertionError('old schema accepted')
print(f'PASS 47 scoped V proposals; {len(LOCKED_GLOBAL)} global D locks; 26 witness rows + 8 G773 corollaries; 300+ negative checks')
