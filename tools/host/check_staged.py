#!/usr/bin/env python3
"""Static source coverage for every staged phase and all core Lean source roots."""
import csv, json, re, subprocess, sys, tomllib
from pathlib import Path
if not __debug__: raise RuntimeError('Assertions required')
ROOT=Path(__file__).resolve().parents[2]
def latest_plan():
    # The latest candidate directory, not the latest surviving STAGING file,
    # is authoritative. Removing the latest plan must fail, not fall back.
    candidates=sorted(p for p in (ROOT/'PHASE_III').iterdir()
        if p.is_dir() and re.fullmatch(r'Phase3_\d{4}',p.name) and ((p/'CANDIDATE_INDEX.tsv').is_file() or (p/'STAGING.json').is_file() or any(p.glob('*.lean'))))
    assert candidates, 'missing candidate directories'
    current=candidates[-1]
    path=current/'STAGING.json'
    assert path.is_file(), ('missing current staging plan',current.name)
    plan=json.loads(path.read_text())
    keys={'integration_phases','new_detached_phases','integration_named_targets','new_detached_named_targets','baseline','status'}
    assert set(plan)==keys, ('invalid staging schema',path)
    for key in ('integration_phases','new_detached_phases'):
        assert isinstance(plan[key],list) and all(isinstance(p,str) and re.fullmatch(r'Phase3_\d{4}',p) for p in plan[key]),key
    assert plan['new_detached_phases']==[current.name], ('stale staging plan',current.name)
    for key in ('integration_named_targets','new_detached_named_targets'):
        assert type(plan[key]) is int and plan[key]>=0,key
    base=(ROOT/plan['baseline']).resolve()
    assert ROOT in base.parents and base.is_file(), 'missing or unsafe baseline'
    return plan
plan=latest_plan()
phases=plan['integration_phases']+plan['new_detached_phases']
assert len(phases)==len(set(phases))
assert phases==sorted(phases), 'out-of-order staged phases'
for phase in phases:
    d=ROOT/'PHASE_III'/phase
    rows=list(csv.DictReader((d/'CANDIDATE_INDEX.tsv').open(),delimiter='\t'))
    assert {r['file'] for r in rows}=={p.name for p in d.glob('*.lean')},phase
    subprocess.run([sys.executable,'-B',str(ROOT/'tools/host/isolated_delta.py'),'order',phase],check=True,stdout=subprocess.DEVNULL)
assert sum(len(list(csv.DictReader((ROOT/'PHASE_III'/p/'CANDIDATE_INDEX.tsv').open(),delimiter='\t'))) for p in plan['integration_phases'])==plan['integration_named_targets']
assert sum(len(list(csv.DictReader((ROOT/'PHASE_III'/p/'CANDIDATE_INDEX.tsv').open(),delimiter='\t'))) for p in plan['new_detached_phases'])==plan['new_detached_named_targets']
cfg=tomllib.loads((ROOT/'lakefile.toml').read_text())
from plan_incremental import inventory
_,_,registered=inventory(ROOT)
for p in (ROOT/'PHASE_III').glob('Phase3_*/CANDIDATE_INDEX.tsv'):
    rs=list(csv.DictReader(p.open(),delimiter='\t'))
    if any(p.parent.name+'.'+Path(row['file']).stem not in registered for row in rs):
        assert p.parent.name in phases, ('unregistered phase omitted',p.parent.name)
roots={ROOT/lib['srcDir'] for lib in cfg['lean_lib']}|{ROOT/'PHASE_III'}
files={p for d in roots for p in d.rglob('*.lean') if not {'HOST_EVIDENCE','DOT_REVIEW','BRIDGE_HOST_EVIDENCE'}.intersection(p.relative_to(ROOT).parts)}
for p in sorted(files):
    # Conservative lexical boundary scan, including unregistered source files.
    for line in p.read_text().splitlines():
        match=re.match(r'^\s*(?:(?:public|private|meta)\s+)*import\b(.*)$',line)
        if match:
            assert not re.search(r'(?<![\w.])(?:Mathlib|Bridge|Kinematics|Dynamics)(?=\.|\s|$)',match[1]),('forbidden import',str(p.relative_to(ROOT)),line)
print(f'PASS staged census: {len(phases)} phases; core boundary: {len(files)} Lean source files')
