#!/usr/bin/env python3
"""Validate exact HOST_0200b comparison source and log evidence, not a new Lean run."""
import csv, hashlib, json, re, subprocess, sys, zipfile
from pathlib import Path
assert __debug__
R=Path(__file__).resolve().parents[1]; H=R/'RECOVERY_EVIDENCE/HOST_0200b'; B=R/'CONTINUUM_RESEARCH/MATHLIB_BRIDGE'
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
digest=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads(p.read_text())
s=load(R/'CURRENT_RELEASE_EVIDENCE/STATUS.json')
assert s['comparison_baseline']=='HOST_0200b' and s['comparison_audit_declarations']==15746
assert sha(H/'Phase3_0200b_HOSTLOGS.zip')==s['comparison_host_logs_sha256']
assert sha(H/'HOST_COMPARISON_SNAPSHOT.json')==s['comparison_snapshot_sha256']
assert sha(H/'Phase3_0200b_HOSTPATCH.zip')=='8d36318403b887edfa4c67fee5f52fe8cc91867e94df9bac2e56e7cf9c5f7bfd'
assert sha(H/'CLAUDE_TO_CHATGPT_PHASE3_0200b_HOST_RECONCILED_REVIEW.md')=='e0a722a67f1786e932fdfe8addb2eb8ad492738cdf90b9faca4fdc0d9d0f4f95'
with zipfile.ZipFile(H/'Phase3_0200b_HOSTLOGS.zip') as z:
 prefix='Phase3_0200b_HOSTLOGS/'
 def member(n):return z.read(prefix+n)
 assert z.testzip() is None
 for line in member('SHA256SUMS_ALL').decode().splitlines():
  h,p=line.split(maxsplit=1);assert digest(member(p.removeprefix('./')))==h,p
 assert member('CMP/comparison_source_before.log')==(H/'HOST_COMPARISON_SNAPSHOT.json').read_bytes()
 omitted=[]
 for line in member('CMP/SHA256SUMS').decode().splitlines():
  h,p=line.split(maxsplit=1);p=p.removeprefix('./')
  if p=='comparison.ndjson':omitted.append(p);assert prefix+'CMP/'+p not in z.namelist();continue
  assert digest(member('CMP/'+p))==h,p
 assert omitted==['comparison.ndjson'] and b'truncated mid-line' in member('NDJSON_NOTE.txt')
 timings={r['step']:r['exit'] for r in csv.DictReader(member('CMP/TIMINGS.tsv').decode().splitlines(),delimiter='\t')}
 assert all(timings[n]=='0' for n in ('preflight','comparison_source_before','comparison_build','comparison_endpoint_profiles','comparison_audit_prepare','comparison_audit'))
 assert timings['comparison_export']=='143' and 'comparison_check' not in timings
 assert member('CMP/TECHNICAL_BLOCKED.txt').strip()==b'BLOCKED: exit 143'
 assert member('CMP/vendor_warnings.txt')==b''
 log=member('CMP/comparison_build.log').decode();assert 'Build completed successfully (5398 jobs).' in log
 assert not re.search(r'^warning:|^error[:(]|sorryAx|declaration uses.*sorry',log,re.M)
 assert member('CMP/comparison_audit.log').strip()==b'Vendor axiom audit passed: 15746 declarations'
 targets={r['declaration']:set(r['axioms'].split(', ')) if r['axioms'] else set() for r in csv.DictReader((R/'RECOVERY_EVIDENCE/HOST_0200/ENDPOINTS.tsv').open(),delimiter='\t') if r['scope']=='classical'}
 found={}
 for n,_,a in re.findall(r"'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",log):
  if n in targets:
   ax=set(a.split(', ')) if a else set();assert n not in found or found[n]==ax;found[n]=ax
 assert len(targets)==78 and found==targets
 diff=member('names/CONSTANT_DIFF_old_vs_new.tsv').decode().splitlines();assert len(diff)==18 and all('._simp_' in l for l in diff)
 assert sum(l.startswith('\t') for l in diff)==2
old=load(B/'COMPARISON_BASELINE_0200.json')['snapshot'];new=load(B/'COMPARISON_BASELINE_0200b.json')['snapshot'];assert new==load(H/'HOST_COMPARISON_SNAPSHOT.json')
assert all(old[k]==new[k] for k in old if k!='comparison_sources')
rows=list(csv.DictReader((R/'tools/host/vendor_cleanup/SHA256.tsv').open(),delimiter='\t'));assert len(rows)==128
assert {r['path'] for r in rows}=={n for n,h in old['comparison_sources'].items() if new['comparison_sources'][n]!=h}
for r in rows:
 n=r['path'];assert r['before_sha256']==old['comparison_sources'][n] and r['after_sha256']==new['comparison_sources'][n]==sha(B/n)
with zipfile.ZipFile(H/'Phase3_0200b_HOSTPATCH.zip') as z:
 prefix='Phase3_0200b_HOSTPATCH/'
 for line in z.read(prefix+'SHA256SUMS_ALL').decode().splitlines():
  h,p=line.split(maxsplit=1);assert digest(z.read(prefix+p.removeprefix('./')))==h,p
 for n in z.namelist():
  if n.startswith(prefix+'patched_files/') and n.endswith('.lean'):assert z.read(n)==(B/n.removeprefix(prefix+'patched_files/')).read_bytes()
subprocess.run([sys.executable,'-B',str(B/'tools/comparison_status.py')],check=True)
print('PASS HOST_0200b exact 128-file delta, 78 profiles, zero-warning build and 15746-declaration audit; full export BLOCKED, checker NOT_RUN; partial NDJSON intentionally omitted')
