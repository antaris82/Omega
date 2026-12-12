#!/usr/bin/env python3
"""Rev47 regression tests of the head-level D/V policy. Not a theorem checker."""
from pathlib import Path
import json
from validate_astra_actions import validate,LOCKED_GLOBAL,HEADS,WITNESS_NAMES
HERE=Path(__file__).resolve().parent
p=json.loads((HERE/'ASTRA_PREMISE_SCOPE.json').read_text())
assert len(LOCKED_GLOBAL)==32
assert len(HEADS)==47
assert len(WITNESS_NAMES)==34
new=[w for w in p['certified_implication_witnesses'] if int(w['id'].split('-')[1])>=21]
assert len(new)==6

def accept(action):validate({'schema':'cnna.astra-actions.v2','actions':[action]})
def reject(action):
  try:accept(action)
  except AssertionError:return
  raise AssertionError('BYPASS ACCEPTED: '+str(action))

def scoped(head,target='LocalStar.Rootless.r27NamedRealNear_of_lpo'):
 return dict(premise_head=head,kind='attempt_local_discharge',source_declaration=head,target_declaration=target,
             local_scope='One specific named response with fully supplied rational representatives and a modulus.',
             replacement_inputs=['explicit rational representatives','explicit Cauchy modulus'],
             result_claim='weaker_assumptions_only',review_status='requires_semantic_review')
for h in HEADS:
 accept(scoped(h))
for h in LOCKED_GLOBAL:
 for k in ('attempt_global_derivation','explore_relation'):
  reject(dict(premise_head=h,kind=k,source_declaration=h))
for w in new:
 h=w['source_head']
 reject(scoped(h,w['theorem']))
for c in p['certified_closed_corollaries_staged']:
 reject(scoped('TreeR.LPO',c))
for h in ['TreeR.ZeroOrApart','LocalStar.Rootless.r32DecidedCountableChoice']:
 reject(dict(premise_head=h,kind='attempt_global_derivation',source_declaration=h))
# WIT-08 must come from L2Codes and must not mention K/TOField.
wit08=next(w for w in p['certified_implication_witnesses'] if w['id']=='WIT-08')
assert wit08['module']=='LocalStar.L2Codes'
assert wit08['scope_condition'].startswith('For every b : TreeN, BinaryChoice')
assert 'no K and no TOField' in wit08['scope_condition']
assert 'import LocalStar.L2Codes' in (HERE/'STAGED_G773/L2CodesImportProbe.lean').read_text().splitlines()
assert 'import LocalStar.L2Codes' in (HERE/'STAGED_G773/G773TransitiveLockWitnesses.lean').read_text().splitlines()
print('PASS 47 local actions, 32 globally blocked heads, six witness bypasses, eight G773 corollary targets and L2Codes imports')
