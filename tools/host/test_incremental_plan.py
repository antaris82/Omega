#!/usr/bin/env python3
"""Pure Python regression tests; never claims a Lean build."""
import csv, json, shutil, tempfile
from pathlib import Path
from plan_incremental import ROOT, inventory, plan, emit, sha, clean_hashes

checks=0
def check(x):
    global checks
    assert x
    checks+=1

def reject(fn, substring):
    global checks
    try: fn()
    except SystemExit as exc: assert substring in str(exc),str(exc);checks+=1
    else: raise AssertionError('Expected rejection: '+substring)

with tempfile.TemporaryDirectory() as d:
    r=Path(d)/'src';r.mkdir(); (r/'tools/export').mkdir(parents=True)
    (r/'lean-toolchain').write_text('test-toolchain\n'); (r/'lake-manifest.json').write_text('{}\n')
    def sources(extra=False, removed=False):
        globs='["A", "B"'+(', "New"' if extra else '')+']'
        cfg='name="Test"\ndefaultTargets=["Main"]\n[[lean_lib]]\nname="Main"\nsrcDir="."\nglobs='+globs+'\n[[lean_lib]]\nname="Optional"\nsrcDir="."\nglobs='+('["C", "D"]' if not removed else '["C"]')+'\n'
        (r/'lakefile.toml').write_text(cfg)
        for f,t in {'A.lean':'def a := 1\n','B.lean':'import A\ndef b := a\n','C.lean':'import B\ndef c := b\n','D.lean':'def d := 0\n'}.items():
            if not (r/f).exists(): (r/f).write_text(t)
        if extra:(r/'New.lean').write_text('import A\ndef x := a\n')
        refresh()
    def refresh():
        _,_,mods=inventory(r)
        with (r/'tools/export/PROJECT_MODULES.tsv').open('w') as f:
            w=csv.writer(f,delimiter='\t');w.writerow(['module','source','scope','sha256']); w.writerows([n,v['source'],v['scope'],v['sha256']] for n,v in mods.items())
    sources();cfg,libs,mods=inventory(r)
    base={'release':'test','last_full_release':'test','baseline_kind':'FULL_RELEASE_HOST_CONFIRMED','toolchain':'test-toolchain','lake_manifest_sha256':sha(r/'lake-manifest.json'),'package_settings':{'name':'Test'},'libraries':libs,'defaultTargets':['Main'],'modules':mods}
    check(plan(r,base)['affected']==[])
    (r/'A.lean').write_text('def a := 2\n')
    reject(lambda:plan(r,base),'Stale source hash')
    refresh(); p=plan(r,base)
    check(p['changed']==['A']);check(p['affected']==['A','B','C']);check(p['optional_libraries']==['Optional']);check(p['math_audit']==['A','B','C']);check('D' not in p['affected'])
    sources(extra=True);p=plan(r,base);check(p['changed']==['A','New']);check(p['affected']==['A','B','C','New'])
    sources(extra=True,removed=True);reject(lambda:plan(r,base),'Module removed')
    sources(extra=True);(r/'lean-toolchain').write_text('different');reject(lambda:plan(r,base),'Toolchain changed');(r/'lean-toolchain').write_text('test-toolchain')
    (r/'lake-manifest.json').write_text('{"changed":true}');reject(lambda:plan(r,base),'Dependency manifest changed');(r/'lake-manifest.json').write_text('{}\n')
    # exercise actual template generation, without elaborating Lean
    out=Path(d)/'generated'; names=['Phase3_0003.LimitGeometry','Phase3_0003.LimitContracts']
    emit(ROOT,out,{'baseline':'test','changed':[names[0]],'affected':names,'math_audit':names,'optional_libraries':[]},True)
    audit=(out/'IncrementalAudit.lean').read_text();prem=(out/'DeltaPremiseIndex.lean').read_text()
    check('import '+names[0] in audit and 'import Phase3_0001.Dynamics' not in audit)
    check('INCREMENTAL FAIL-CLOSED PASS' in audit and 'if m.toString.startsWith "Phase3_" then' in audit)
    check('import Phase3_0001.Dynamics' in prem and 'def exportProjectModules : Array Name := #[\n  `'+names[0] in prem)
    check(prem.count('def exportProjectModules')==1 and '#premiseIndex' in prem)
    manifest=r/'CLEAN_MANIFEST.tsv'; files=[p for p in r.rglob('*') if p.is_file()]
    with manifest.open('w') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(['path','sha256']);w.writerows([x.relative_to(r).as_posix(),sha(x)] for x in files)
    clean_hashes(r);checks+=1
    (r/'D.lean').write_text('changed')
    reject(lambda:clean_hashes(r),'Clean file inventory/hash mismatch')
print(f'PASS {checks} planner/coverage/template/integrity regression checks (Python only)')
