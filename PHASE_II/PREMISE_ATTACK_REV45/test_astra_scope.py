#!/usr/bin/env python3
import json
from pathlib import Path
from validate_astra_actions import validate,HEADS,PRIORITY,WITNESS_NAMES
P=Path(__file__).resolve().parent
policy=json.loads((P/'ASTRA_PREMISE_SCOPE.json').read_text())
assert len(HEADS)==47 and len(PRIORITY)==32 and len(WITNESS_NAMES)==36

def action(h,k):return dict(premise_head=h,kind=k,source_declaration=h)
def accepts(x):assert validate({'schema':'cnna.astra-actions.v3','actions':[x]})
def rejects(x):
 try:validate({'schema':'cnna.astra-actions.v3','actions':[x]})
 except AssertionError:return
 raise AssertionError('Unsafe, malformed action passed: '+str(x))
for h in HEADS:
 accepts(action(h,'attempt_global_derivation'))
 accepts(action(h,'explore_relation'))
 accepts(action(h,'audit_todo'))
 a={**action(h,'attempt_local_discharge'),
    'target_declaration':'LocalStar.Rootless.r27NamedRealNear_of_lpo',
    'local_scope':'One explicitly named finite-energy response with a certificate and chosen modulus.',
    'replacement_inputs':['given rational representative sequence','explicit modulus'],
    'result_claim':'weaker_assumptions_only','review_status':'requires_semantic_review'}
 accepts(a)
 for change in [{'target_declaration':'TreeR.zeroOrApart_iff_lpo'}, {'target_declaration':''},
  {'replacement_inputs':[]},{'local_scope':''},{'review_status':'approved'},
  {'result_claim':'unconditional_global_axiom'}]:
  q=dict(a);q.update(change);rejects(q)
for h in PRIORITY:
 accepts(action(h,'attempt_global_derivation'))
for target in WITNESS_NAMES:
 q=dict(a);q['target_declaration']=target;rejects(q)
for h in ['TreeR.LPO','TreeR.ZeroOrApart','LocalStar.Rootless.r32DecidedCountableChoice','TreeR.ChoiceNN','RayUniform.FanPrinciple']:
 accepts(action(h,'attempt_global_derivation'))
for kind in ['recommend_reopen_future','recommend_defer_future','recommend_merge_dossiers']:
 q=action('TreeR.LPO',kind)
 q.update(candidate_dossier='FP-LOG-01',decision_reason='New explicit proof dependencies justify a focused convergence attempt.')
 accepts(q)
 q['decision_reason']='';rejects(q)
for bad in [{'kind':'unknown'},{'project_id':'FP-LOG-01'},{'source_declaration':''},{'premise_head':'Unregistered.Head'}]:
 q=action('TreeR.LPO','explore_relation');q.update(bad);rejects(q)
try:validate({'schema':'cnna.astra-actions.v2','actions':[]})
except AssertionError:pass
else:raise AssertionError('Obsolete action format was accepted')
print('PASS Rev48 research autonomy: 47 global D + 47 local V proposals; 32 formerly blocked allowed; 36 strength witnesses cannot be mislabelled as local relief; negative tests')
