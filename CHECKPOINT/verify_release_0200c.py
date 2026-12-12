#!/usr/bin/env python3
"""Validate retained HOST_0200c evidence; never infer a replay from a hash alone."""
import csv, hashlib, json, re, zipfile
from pathlib import Path
assert __debug__
R=Path(__file__).resolve().parents[1]
H=R/'RECOVERY_EVIDENCE/HOST_0200c'; E=R/'CURRENT_RELEASE_EVIDENCE'
def digest(b):return hashlib.sha256(b).hexdigest()
def sha(p):return digest(p.read_bytes())
s=json.loads((E/'STATUS.json').read_text())['reproduction_0200c']
for n,h in s['incoming_sha256'].items():assert sha(H/n)==h,n
with zipfile.ZipFile(H/'Phase3_0200c_HOSTLOGS.zip') as z:
    assert z.testzip() is None
    p='Phase3_0200c_HOSTLOGS/'; names=set(z.namelist())
    def get(n):return z.read(p+n)
    def hashes(n):return {v.lstrip('*').removeprefix('./'):h for h,v in (l.split(maxsplit=1) for l in get(n).decode().splitlines())}
    outer=hashes('SHA256SUMS_ALL');assert len(outer)==310
    assert set(outer)=={n.removeprefix(p) for n in names if not n.endswith('/') and n!=p+'SHA256SUMS_ALL'}
    for n,h in outer.items():assert digest(get(n))==h,n
    runs={k:next(n.removeprefix(p).rsplit('/',1)[0] for n in names if n.startswith(p+'CNNA_0200b_'+k+'_') and n.endswith('/TIMINGS.tsv') and n.count('/')==2) for k in ('NATIVE','SCOPED','COMPARISON')}
    for k,d in runs.items():
        rows=list(csv.DictReader(get(d+'/TIMINGS.tsv').decode().splitlines(),delimiter='\t'));assert rows and all(t['exit']=='0' for t in rows),k
        marker={'NATIVE':'NATIVE_PASS','SCOPED':'COMPARISON_SCOPED_PASS','COMPARISON':'COMPARISON_BUILD_PASS'}[k]
        assert get(d+'/'+marker+'.txt').startswith(b'PASS')
        assert p+d+'/TECHNICAL_BLOCKED.txt' not in names
    n=runs['NATIVE']; c=runs['COMPARISON']; q=runs['SCOPED']
    mh=hashes(n+'/SHA256SUMS'); sh=hashes(q+'/SHA256SUMS')
    export_hashes=hashes('NATIVE_EXPORT_SHA256_equal_to_CURRENT_RELEASE_EVIDENCE.txt');assert len(export_hashes)==7
    for rel,h in export_hashes.items():
        assert mh[rel]==sha(E/Path(rel).name)==h,rel
        if p+n+'/'+rel in names:assert get(n+'/'+rel)==(E/Path(rel).name).read_bytes(),rel
    retained={'serial/Axiom-merged.log':R/'RECOVERY_EVIDENCE/HOST_0200/Axiom-merged.log','serial/Premise-merged.log':E/'premises.tsv'}
    for rel,f in retained.items():assert mh[rel]==sha(f)
    expected_shards={f'serial/shards/{kind}{i:02}.log' for kind in ('Axiom','Premise') for i in range(1,17)}
    omitted=[]
    for k,d in runs.items():
        for rel,h in hashes(d+'/SHA256SUMS').items():
            if p+d+'/'+rel in names:assert digest(get(d+'/'+rel))==h,(k,rel)
            elif k=='NATIVE':assert rel in export_hashes or rel in retained or rel in expected_shards;omitted.append(rel)
            else:assert k=='SCOPED' and rel.startswith('scoped/') and rel.endswith('.ndjson') and get(d+'/'+rel+'.sha256').decode().split()[0]==h;omitted.append(rel)
    assert len(omitted)==47 and expected_shards<=set(omitted)
    for rel,h in hashes(n+'/incremental/SHA256SUMS').items():assert digest(get(n+'/incremental/'+rel))==h
    assert 'Lean default kernel accepts the solution' in get(n+'/check.log').decode()
    assert 'INCREMENTAL FAIL-CLOSED PASS: 822 modules, 31808 constants' in get(n+'/scope_audit.log').decode()
    assert 'PASS SERIAL EXPORTS' in get(n+'/global_exports.log').decode()
    assert get(n+'/native_endpoint_profiles.log').strip()==b'PASS native 23 host-confirmed endpoint profiles'
    expected={r['declaration'] for r in csv.DictReader((R/'RECOVERY_EVIDENCE/HOST_0200/ENDPOINTS.tsv').open(),delimiter='\t') if r['scope']=='classical'}
    scope={m:v.split() for m,v in (l.split('\t') for l in get(q+'/scoped/scope.tsv').decode().splitlines())}
    actual=[name for vs in scope.values() for name in vs];assert len(scope)==9 and len(actual)==len(set(actual))==78 and set(actual)==expected
    rows=list(csv.DictReader(get(q+'/scoped/results.tsv').decode().splitlines(),delimiter='\t'));assert len(rows)==9 and {r['module'] for r in rows}==scope.keys()
    for r in rows:
        assert r['export_exit']==r['checker_exit']=='0'
        log=get(q+'/scoped/'+r['module']+'.check.log').decode();assert 'Lean default kernel accepts the solution' in log and 'Uses axioms: propext, Quot.sound, Classical.choice' in log and 'error:' not in log
    for d in (q,c):
        assert get(d+'/vendor_warnings.txt')==b''
        assert get(d+'/comparison_audit.log').strip()==b'Vendor axiom audit passed: 15746 declarations'
        assert get(d+'/comparison_endpoint_profiles.log').strip()==b'PASS classical 78 host-confirmed endpoint profiles'
        snap=(R/'RECOVERY_EVIDENCE/HOST_0200b/HOST_COMPARISON_SNAPSHOT.json').read_bytes()
        for f in ('comparison_source_before.log','comparison_source_after_build.log'):
            assert get(d+'/'+f)==snap
    neg=get('negctl/neg.check.log');assert b'Axiom \'sorryAx\' is not permitted' in neg and b'Lean default kernel accepts the solution' in neg
    assert b'Uses no axioms' in get('negctl/pos.check.log')
print('PASS HOST_0200c: 310 retained manifest entries; 7 export hash matches; all 3 mode timing tables; 9 checker groups / 78 endpoints; 47 intentionally omitted raw files (38 native, 9 scoped). No new Lean run.')
