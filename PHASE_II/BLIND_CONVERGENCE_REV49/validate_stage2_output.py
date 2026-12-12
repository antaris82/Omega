#!/usr/bin/env python3
"""Stage2 taxonomy accounting, not a guarantee of editorial truth."""
from pathlib import Path
import json,sys
here=Path(__file__).resolve().parent;root=here.parents[1]
result=json.loads(Path(sys.argv[1]).read_text())
k=json.loads((root/'PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/KNOWLEDGE_PROJECTION.json').read_text())
schema=json.loads((here/'FORMAL_EVIDENCE_SCHEMAS.json').read_text())
assert result.get('schema')=='cnna.blind-convergence.stage2.v1'
assert all(x in result for x in schema['stage2']['required'])
assert len(result['stage1_output_sha256'])==64 and len(result['stage1_bundle_sha256'])==64
thread_ids={x['id'] for x in k['threads']}; sub_ids={x['id'] for x in k['subthreads']}
assert len(thread_ids)==70 and len(sub_ids)==61
th=result['taxonomy_evaluations'];sb=result['subthread_evaluations']
assert len(th)==len(thread_ids) and {x['original_thread_id'] for x in th}==thread_ids
assert len(sb)==len(sub_ids) and {x['subthread_id'] for x in sb}==sub_ids
allowed=set(schema['stage2']['status_values'])
for row in th:
 assert all(c in row for c in schema['stage2']['taxonomy_evaluation_required'])
 assert row['status'] in allowed,row['original_thread_id']
 if row['status'] not in {'unreviewed','not_assessed','unsupported'}:
  assert row['evidence'],('supported/refuted without evidence',row['original_thread_id'])
for row in sb:
 assert all(c in row for c in schema['stage2']['subthread_evaluation_required'])
 assert row['status'] in allowed,row['subthread_id']
 if row['status'] not in {'unreviewed','not_assessed','unsupported'}:
  assert row['evidence'],('subthread finding without evidence',row['subthread_id'])
mem=result['membership_coverage']
assert mem['total']==len(k['module_memberships'])==1481
assert isinstance(mem['checked'],int) and isinstance(mem['not_assessed'],int)
assert mem['checked']>=0 and mem['not_assessed']>=0
assert mem['checked']+mem['not_assessed']==1481
assert isinstance(result['unsupported_claims'],list) and isinstance(result['unreviewed_coverage'],str)
print('PASS Stage2 ACCOUNTING all 70 threads / 61 subthreads; checked memberships',mem['checked'],'not assessed',mem['not_assessed'])
