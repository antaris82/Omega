#!/usr/bin/env python3
"""Prepare a real Lake integration worktree without promoting the historical knowledge registry."""
import argparse,csv,hashlib,json,re,shutil,subprocess,sys,tomllib
from pathlib import Path
from plan_incremental import inventory,clean_hashes,plan,sha
ROOT=Path(__file__).resolve().parents[2]
if not __debug__: raise RuntimeError('Assertions required')
a=argparse.ArgumentParser(description=__doc__);a.add_argument('worktree',type=Path);a.add_argument('--copy-cache',action='store_true');args=a.parse_args()
W=args.worktree.resolve();assert not W.exists() and W!=ROOT and ROOT not in W.parents
clean_hashes(ROOT)
subprocess.run([sys.executable,'-B',str(ROOT/'tools/host/check_staged.py')],check=True)
stage=json.loads((ROOT/'PHASE_III/Phase3_0127/STAGING.json').read_text());base=json.loads((ROOT/stage['baseline']).read_text())
assert sha(ROOT/stage['baseline'])=='a47cd427ed991bbf2a1b75d9cd20c98757e9fee1aa17a2dbfcc48fd5d01add86'
cfg,libs,mods=inventory(ROOT);assert mods==base['modules'] and libs==base['libraries'] and cfg['defaultTargets']==base['defaultTargets']
# Do not modify the source release or its host evidence. A copied cache is optional.
ignore={'.git','__pycache__','CLEAN_HOST_LOGS'}| (set() if args.copy_cache else {'.lake'})
shutil.copytree(ROOT,W,ignore=shutil.ignore_patterns(*ignore))
new=[]
for phase in stage['integration_phases']:
    d=W/'PHASE_III'/phase
    rs=list(csv.DictReader((d/'CANDIDATE_INDEX.tsv').open(),delimiter='\t'))
    new.extend(phase+'.'+Path(f).stem for f in sorted({r['file'] for r in rs}))
assert len(new)==11 and not (set(new)&mods.keys())
# Host-proven strengthening of the no-section result. Preserve the old archive and its evidence.
q=W/'PHASE_III/Phase3_0125/QuaternionFixture.lean';s=q.read_text();s=re.sub(r'\bUnit\b','LiftedUnit',s)
old='''theorem no_unit_preserving_lift (s : Visible → LiftedUnit)
    (hs : ∀ x, visible (s x) = x) (h1 : s (visible one) = one)
    (hm : ∀ x y, s (vMul x y) = mul (s x) (s y)) : False := by'''
newhead='''private theorem p3ee_idem_eq_one (q : LiftedUnit) (h : mul q q = q) : q = one := by
  obtain ⟨a,b,c⟩ := q
  cases a <;> cases b <;> cases c <;> first | rfl | (exact absurd h (by decide))

theorem no_unit_preserving_lift (s : Visible → LiftedUnit)
    (hs : ∀ x, visible (s x) = x)
    (hm : ∀ x y, s (vMul x y) = mul (s x) (s y)) : False := by
  have h1 : s (visible one) = one :=
    p3ee_idem_eq_one _ (by have h := hm (visible one) (visible one); exact h.symm)'''
assert old in s;q.write_text(s.replace(old,newhead))
for phase in stage['integration_phases']:
    d=W/'PHASE_III'/phase
    for p in d.glob('*.lean'):
        s=p.read_text();t=s.replace('ResponseSpinFixture.Unit','ResponseSpinFixture.LiftedUnit')
        if s!=t:p.write_text(t)
    idx=d/'CANDIDATE_INDEX.tsv';rs=list(csv.DictReader(idx.open(),delimiter='\t'))
    for r in rs:
        p=d/r['file'];r['sha256']=sha(p);short=r['declaration'].rsplit('.',1)[-1]
        hits=[i for i,l in enumerate(p.read_text().splitlines(),1) if re.match(r'^\s*(?:theorem|def|abbrev|structure|inductive)\s+'+re.escape(short)+r'(?=\s|:|\()',l)]
        assert len(hits)==1,(p,short,hits);r['line']=str(hits[0])
    with idx.open('w') as f:
        writer=csv.DictWriter(f,fieldnames=rs[0].keys(),delimiter='\t',lineterminator='\n');writer.writeheader();writer.writerows(rs)
# Add actual default-target module ownership and canonical export coverage.
p=W/'lakefile.toml';s=p.read_text();needle='globs = ["Phase3_0124.DarkAccess"';assert s.count(needle)==1
p.write_text(s.replace(needle,'globs = ['+','.join(json.dumps(m) for m in new)+',"Phase3_0124.DarkAccess"'))
p=W/'tools/export/ExportDeps_All.lean';s=p.read_text();needle='def exportProjectModules : Array Name := #[\n';assert s.count(needle)==1
p.write_text(''.join(f'import {m}\n' for m in new)+s.replace(needle,needle+''.join(f'  `{m},\n' for m in new)))
cfg,libs,now=inventory(W);assert set(now)-set(mods)==set(new) and all(now[m]==v for m,v in mods.items())
p=W/'tools/export/PROJECT_MODULES.tsv'
with p.open('w') as f:
    wr=csv.DictWriter(f,fieldnames=['module','source','scope','sha256'],delimiter='\t',lineterminator='\n');wr.writeheader()
    for m,v in sorted(now.items()):wr.writerow({'module':m,**{k:v[k] for k in ('source','scope','sha256')}})
# Remove duplicated comparison sources only in the pending integration worktree.
B=W/'CONTINUUM_RESEARCH/MATHLIB_BRIDGE';moves={}
for rel,core in [('Phase3_0125/MarkedChart.lean','PHASE_III/Phase3_0125/MarkedChart.lean'),('Bridge/MarkedAlgebras.lean','PHASE_III/Phase3_0126/MarkedAlgebras.lean')]:
    p=B/rel;assert p.read_bytes()==(W/core).read_bytes();moves[rel]={'core_path':core,'sha256':sha(p)};p.unlink()
p=B/'lakefile.toml';s=p.read_text();needle='\n[[lean_lib]]\nname = "BridgeCoreCandidates"\nglobs = ["Phase3_0125.MarkedChart"]';assert s.count(needle)==1;p.write_text(s.replace(needle,''))
# No bridge references to the retired module may remain. Existing MarkedChart imports now resolve to core.
for p in (B/'Bridge').rglob('*.lean'):
    assert not re.search(r'^\s*import\s+Bridge\.MarkedAlgebras\b',p.read_text(),re.M),p
# Clear only generated local comparison build outputs in the COPY, not cached Mathlib packages.
if (B/'.lake/build').exists():shutil.rmtree(B/'.lake/build')
p=B/'tools/vendor_axiom_audit.py';s=p.read_text();s=s.replace('"Bridge", "Phase3_0125"','"Bridge"');p.write_text(s)
# Historical migration and snapshot records are intentionally not rewritten as if host-confirmed.
record={'status':'PENDING_HOST_BUILD_AND_NEW_COMPARISON_AUDIT','retired_copies':moves,'historical_snapshot_sha256':sha(B/'COMPARISON_BASELINE.json'),'historical_migration_sha256':sha(B/'SOURCE_MIGRATION_DELTA.tsv'),'new_core_modules':new,'host_baseline_sha256':sha(W/stage['baseline']),'registry_and_kernel_graph':'frozen; do not treat worktree as release-consistent until actual exports are merged'}
(W/'PHASE_III/Phase3_0127/INTEGRATION_WORKTREE.json').write_text(json.dumps(record,indent=2)+'\n')
# Generate integrity binding for the pending worktree; never replace the release registry.
manifest=W/'CLEAN_MANIFEST.tsv';excluded={'.lake','.git','__pycache__','CLEAN_HOST_LOGS'}
manifest.write_text('path\tsha256\n'+''.join(f'{p.relative_to(W).as_posix()}\t{sha(p)}\n' for p in sorted(W.rglob('*')) if p.is_file() and p!=manifest and not excluded.intersection(p.relative_to(W).parts)))
clean_hashes(W);delta=plan(W,base);assert set(delta['changed'])==set(new) and set(delta['affected'])==set(new)
subprocess.run([sys.executable,'-B',str(W/'tools/host/check_staged.py')],check=True)
print(f'PREPARED {W}: {len(new)} real Lake modules, {len(now)} total. No kernel or production promotion claimed.')
