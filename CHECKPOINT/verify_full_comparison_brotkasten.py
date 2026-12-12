#!/usr/bin/env python3
"""Validate the retained Brotkasten full comparison replay; raw NDJSON is not supplied."""
import csv, hashlib, json, re, subprocess, sys, tarfile, tempfile
from pathlib import Path
if not __debug__:
    raise RuntimeError('Assertions required')
R=Path(__file__).resolve().parents[1]
E=R/'CURRENT_RELEASE_EVIDENCE'; B=R/'CONTINUUM_RESEARCH/MATHLIB_BRIDGE'
s=json.loads((E/'STATUS.json').read_text())['full_comparison_brotkasten_0200d']
sha=lambda b:hashlib.sha256(b).hexdigest()
a=R/s['evidence_archive']; assert sha(a.read_bytes())==s['evidence_archive_sha256']=='d10e4012c29391bbc7c99c8ec81acdda5cee0e90bc08bcf7e07ac102b20b1904'
run=s['run_id']; files={}
with tarfile.open(a,'r:gz') as t:
    for m in t:
        if m.isdir():
            assert m.name==run
            continue
        assert m.isfile() and m.name not in files and (m.name==run+'.log' or m.name.startswith(run+'/'))
        assert '..' not in Path(m.name).parts and not Path(m.name).is_absolute()
        files[m.name]=t.extractfile(m).read()
def get(n):return files[run+'/'+n]
def hashes(data):
    pairs=[(rel.removeprefix('./'),h) for h,rel in (l.split(maxsplit=1) for l in data.decode().splitlines())]
    result=dict(pairs); assert len(result)==len(pairs) and all(re.fullmatch('[0-9a-f]{64}',h) for h in result.values());return result
mh=hashes(get('SHA256SUMS')); assert len(mh)==17 and set(files)=={run+'/'+n for n in (set(mh)-{'comparison.ndjson'})|{'SHA256SUMS'}}|{run+'.log'}
for n,h in mh.items():
    if n!='comparison.ndjson':assert sha(get(n))==h,n
ex=hashes(get('comparison_export.sha256')); assert set(ex)=={'comparison.ndjson','comparison_source_before.log','comparison_source_after.log'} and all(mh[n]==h for n,h in ex.items());assert ex['comparison.ndjson']==s['export_sha256']
rows=list(csv.DictReader(get('TIMINGS.tsv').decode().splitlines(),delimiter='\t'))
assert [r['step'] for r in rows]==['preflight','comparison_baseline','comparison_source_before','comparison_build','comparison_endpoint_profiles','comparison_audit_prepare','comparison_audit','comparison_source_after_build','comparison_export','comparison_source_after','comparison_check']
assert all(r['exit']=='0' and int(r['elapsed_seconds'])>=0 for r in rows) and {r['step']:int(r['elapsed_seconds']) for r in rows}==s['timings_seconds']
assert get('COMPARISON_PASS.txt').strip()==b'PASS comparison-only verification; native full verification NOT_RUN' and run+'/TECHNICAL_BLOCKED.txt' not in files
assert b'Lean version 4.35.0' in get('preflight.log') and b'eb6cafb' in get('preflight.log')
snap=get('comparison_source_before.log');assert snap==get('comparison_source_after_build.log')==get('comparison_source_after.log') and sha(snap)==s['snapshot_sha256']
assert snap==subprocess.check_output([sys.executable,'-B',str(B/'tools/comparison_status.py'),'--snapshot'],cwd=B)
j=json.loads(snap);assert j==json.loads((B/'COMPARISON_BASELINE_0200b.json').read_text())['snapshot'];assert len(j['comparison_sources'])==506 and len(j['core_import_closure'])==1132 and len(j['configuration_and_evidence'])==10
assert get('vendor_warnings.txt')==b'' and b'Build completed successfully (5398 jobs).' in get('comparison_build.log')
for n in ('comparison_build.log','comparison_export.log','comparison_check.log','comparison_audit.log'):
    assert not re.search(rb'(?im)^(?:error[:(]|warning:)|declaration uses.*sorry|sorryAx',get(n)),n
assert get('comparison_endpoint_profiles.log').strip()==b'PASS classical 78 host-confirmed endpoint profiles'
assert get('comparison_audit.log').strip()==b'Vendor axiom audit passed: 15746 declarations'
assert get('ComparisonAxiomAudit.lean')==subprocess.check_output([sys.executable,'-B','tools/vendor_axiom_audit.py','--foil'],cwd=B)
assert b'Lean default kernel accepts the solution' in get('comparison_check.log')
assert set(re.search(rb'Uses axioms: ([^\r\n]+)',get('comparison_check.log'))[1].decode().split(', '))==set(s['axioms'])=={'propext','Quot.sound','Classical.choice'}
assert get('COMPARISON_PASS.txt').strip() in files[run+'.log']
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'build.log';p.write_bytes(get('comparison_build.log'))
    subprocess.run([sys.executable,'-B',str(R/'tools/host/check_0200_profiles.py'),'--classical-build-log',str(p)],check=True,cwd=R)
assert s['result']=='PASS' and s['warnings']==0 and s['classical_endpoints']==78 and s['audited_declarations']==15746
print('PASS Brotkasten full imported comparison replay: 16 retained manifest hashes, exact 506/1132/10 source/configuration bindings, 11 exits, 78 profiles, 15746 audit declarations, zero warnings, allowed axioms. NDJSON digest reference only; raw payload omitted.')
