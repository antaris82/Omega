#!/usr/bin/env python3
"""Static protocol and fail-closed gate negative tests; synthetic findings are NOT research output."""
from pathlib import Path
import tempfile,zipfile,hashlib,json,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import pack_astra_inputs as mod
sh=json.loads((HERE/'FORMAL_EVIDENCE_SCHEMAS.json').read_text())
assert len(sh['outcomes_equal_status'])==7 and len(set(sh['outcomes_equal_status']))==7
assert 'convergence' in sh['outcomes_equal_status'] and 'no_finding' in sh['outcomes_equal_status']
# A missing true host attestation must not be converted into a fake green stage.
with tempfile.TemporaryDirectory() as d:
 d=Path(d)
 try:mod.attest(d)
 except ValueError as ex:assert 'No genuine' in str(ex)
 else:raise AssertionError('Gate allowed Astra without Lean host')
 # Synthetic bundle only for schema tampering tests, never host-supported mathematics.
 source=b'theorem dummy : True := True.intro\n'
 src='sources/Interfaces/LocalGlobalBridge/Rootless_Global/Dummy.lean'
 fake=d/'synthetic_test_only.zip'
 with zipfile.ZipFile(fake,'w') as z:
  z.writestr('formal/theorem_types.tsv','Dummy.example\tRootless_Global.Dummy\tTrue\n')
  z.writestr(src,source)
 v={'schema':'cnna.blind-convergence.stage1.v1','stage1_bundle_sha256':mod.sha(fake.read_bytes()),
    'protocol_acknowledged':True,'stage1_status':'completed','findings':[],'coverage_note':'No finding in a synthetic test.'}
 result=d/'findings.json';result.write_text(json.dumps(v))
 assert mod.check_stage1_output(result,fake)==v
 # A previous attempt aborted at input verification. Zero findings are not a completed Stage 1.
 v['stage1_status']='stopped_at_input_verification';result.write_text(json.dumps(v))
 try:mod.check_stage1_output(result,fake)
 except ValueError as ex:assert 'not completed' in str(ex)
 else:raise AssertionError('Stopped Stage 1 wrongly allowed through sealing gate')
 v['stage1_status']='completed';result.write_text(json.dumps(v))
 v['findings']=[dict(id='test',outcome='convergence',status='unknown',hypotheses=[],formal_declarations=[],source_evidence=[],countercheck='',limitations='')]
 result.write_text(json.dumps(v))
 try:mod.check_stage1_output(result,fake)
 except ValueError:pass
 else:raise AssertionError('Unanchored claimed convergence passed')
 v['findings'][0]['outcome']='independence';v['findings'][0]['formal_declarations']=[dict(name='Dummy.example',module='Rootless_Global.Dummy',source_path=src[len('sources/'):],source_sha256=mod.sha(source),exact_type='True',axiom_status='unknown')]
 result.write_text(json.dumps(v))
 try:mod.check_stage1_output(result,fake)
 except ValueError:pass
 else:raise AssertionError('Unknown independence passed')
 v['findings'][0]['outcome']='obstruction';v['findings'][0]['exact_type']='False'
 result.write_text(json.dumps(v))
 assert mod.check_stage1_output(result,fake)==v
 # A valid synthetic result can be sealed, but cannot create Stage2 absent actual Lean host attestation.
 commit=d/'commit.json';mod.seal(result,fake,commit)
 b=json.loads(result.read_text());b['findings'][0]['id']='tampered';result.write_text(json.dumps(b))
 try:mod.stage2(d,result,fake,commit,d/'stage2.zip')
 except ValueError as ex:assert 'Stage1 modified after seal' in str(ex),str(ex)
 else:raise AssertionError('Tampered sealed Stage1 incorrectly accepted')
 print('PASS 7 equal outcomes; unanchored rejection; independence-status rejection; missing-host and sealed-stage guards')

# Synthetic Stage2 accounting checks: no finding is not a defect; unreviewed must remain explicit.
import subprocess
from collections import Counter
root=HERE.parents[1]
k=json.loads((root/'PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/KNOWLEDGE_PROJECTION.json').read_text())
with tempfile.TemporaryDirectory() as d:
  d=Path(d);res=d/'stage2.json'
  template=dict(schema='cnna.blind-convergence.stage2.v1',stage1_output_sha256='1'*64,stage1_bundle_sha256='2'*64,
      taxonomy_evaluations=[dict(original_thread_id=x['id'],stage1_finding_ids=[],status='not_assessed',evidence=[],review_label='not_assessed',scope_limitations='Original claim requires source review.') for x in k['threads']],
      subthread_evaluations=[dict(subthread_id=x['id'],status='not_assessed',evidence=[],limitations='Unreviewed') for x in k['subthreads']],
      membership_coverage={'total':1481,'checked':0,'not_assessed':1481},unsupported_claims=[],unreviewed_coverage='All marked unreviewed',conclusion='No mathematical conclusion from unassessed claims.')
  res.write_text(json.dumps(template))
  subprocess.run([sys.executable,'-B',str(HERE/'validate_stage2_output.py'),str(res)],check=True,stdout=subprocess.DEVNULL)
  template['taxonomy_evaluations'].pop();res.write_text(json.dumps(template))
  ret=subprocess.run([sys.executable,'-B',str(HERE/'validate_stage2_output.py'),str(res)],capture_output=True)
  assert ret.returncode!=0,'Omitted thread account was accepted'
print('PASS Stage2 full 70/61/1481 accountability and missing-thread negative test')
