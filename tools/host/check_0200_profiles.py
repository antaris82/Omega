#!/usr/bin/env python3
"""Check actual endpoint coverage and preserve supplied host axiom profiles."""
import argparse, hashlib, json, re
from pathlib import Path
assert __debug__
ROOT=Path(__file__).resolve().parents[2]
D=ROOT/'PHASE_III/Phase3_0200'
B=ROOT/'CONTINUUM_RESEARCH/MATHLIB_BRIDGE/FoilCandidate'
E=ROOT/'RECOVERY_EVIDENCE/HOST_DOT_0200'
expected=json.loads((E/'EXPECTED_PROFILES.json').read_text())

def endpoints(p):
    return re.findall(r'^#print axioms ([\w.]+)$',p.read_text(),re.M)

def order_classical():
    files={p.stem:p for p in B.glob('*.lean')}
    deps={n:set(re.findall(r'^import FoilCandidate\.(\w+)$',p.read_text(),re.M)) for n,p in files.items()}
    assert all(v<=files.keys() for v in deps.values())
    result=[]
    while deps:
        ready=sorted(n for n,v in deps.items() if not v);assert ready,'cycle'
        result+=ready
        for n in ready:del deps[n]
        for v in deps.values():v.difference_update(ready)
    return result

def static():
    files=list(D.glob('*.lean'))+list(B.glob('*.lean'))
    names=[n for p in files for n in endpoints(p)]
    assert len(files)==15 and len(names)==len(set(names))==101 and set(expected)<=set(names)
    assert len(expected)==81
    for v in json.loads((E/'IMPORT_PORTS.json').read_text()):
        data=(ROOT/v['destination']).read_bytes()
        assert hashlib.sha256(data).hexdigest()==v['migrated_sha256']
        s=data.decode();im=re.findall(r'^import (.+)$',s,re.M)
        assert im==v['imports_migrated']
        # The source files have consecutive leading import lines; recover original bytes.
        body=re.sub(r'^import .+\n','',s,flags=re.M)
        original=''.join('import '+m+'\n' for m in v['imports_original'])+body
        assert hashlib.sha256(original.encode()).hexdigest()==v['original_sha256'],v['source']
    order_classical()
    return files

def check(out,native_only):
    total=old=0
    for p in static():
        native=p.parent==D
        if native_only and not native:continue
        log=out/('native' if native else 'classical')/(p.stem+'.log')
        s=log.read_text()
        assert not re.search(r'^(?:warning:|error[:(])|sorryAx|ofReduceBool|declaration uses.*sorry',s,re.M),p
        found={}
        for n,_,a in re.findall(r"^'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",s,re.M):
            assert n not in found;found[n]=set(a.split(', ')) if a else set()
        assert set(found)==set(endpoints(p)),(p,found)
        allowed={'propext','Quot.sound'} if native else {'propext','Quot.sound','Classical.choice'}
        for n,ax in found.items():
            assert ax<=allowed,(n,ax)
            if n in expected:assert ax==set(expected[n]['axioms']),(n,ax,expected[n]);old+=1
        total+=len(found)
        print('PASS coverage and allowed axioms',p.name,len(found))
    print(f'PASS {total} endpoint profiles; {old} identical to supplied host profiles; {total-old} new endpoints')

def check_build_logs(native_log, classical_log):
    import csv
    static()
    rows=list(csv.DictReader((ROOT/'RECOVERY_EVIDENCE/HOST_0200/ENDPOINTS.tsv').open(),delimiter='\t'))
    assert len(rows)==101
    for scope,path,count in [('native',native_log,23),('classical',classical_log,78)]:
        if path is None:continue
        target={r['declaration']:set(r['axioms'].split(', ')) if r['axioms'] else set() for r in rows if r['scope']==scope}
        assert len(target)==count
        found={}
        for n,_,a in re.findall(r"'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",path.read_text()):
            if n not in target:continue
            ax=set(a.split(', ')) if a else set()
            assert n not in found or found[n]==ax,(n,ax)
            found[n]=ax
        assert found==target,(scope,sorted(set(target)-set(found)),[(n,target[n],v) for n,v in found.items() if v!=target[n]])
        print('PASS',scope,count,'host-confirmed endpoint profiles')

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('out',nargs='?',type=Path);a.add_argument('--native-only',action='store_true');a.add_argument('--order',action='store_true');a.add_argument('--static',action='store_true');a.add_argument('--native-build-log',type=Path);a.add_argument('--classical-build-log',type=Path);args=a.parse_args()
    if args.order:print('\n'.join(order_classical()))
    elif args.static:static();print('PASS 15 modules, 101 endpoint names, 81 supplied profiles and import-only source bindings')
    elif args.native_build_log or args.classical_build_log:check_build_logs(args.native_build_log,args.classical_build_log)
    else:check(args.out,args.native_only)
