#!/usr/bin/env python3
"""Prepare a real Lake integration worktree without promoting the historical knowledge registry."""
import argparse,csv,hashlib,json,re,shutil,subprocess,sys,tomllib
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent))
from plan_incremental import inventory,clean_hashes,plan,sha
ROOT=Path(__file__).resolve().parents[2]
if not __debug__: raise RuntimeError('Assertions required')
a=argparse.ArgumentParser(description=__doc__);a.add_argument('worktree',type=Path);a.add_argument('--copy-cache',action='store_true');args=a.parse_args()
W=args.worktree.resolve();assert not W.exists() and W!=ROOT and ROOT not in W.parents
clean_hashes(ROOT)
subprocess.run([sys.executable,'-B',str(ROOT/'tools/host/check_staged.py')],check=True)
stage=json.loads((ROOT/'PHASE_III/Phase3_0186/STAGING.json').read_text());base=json.loads((ROOT/stage['baseline']).read_text())
assert sha(ROOT/stage['baseline'])=='2b439e37b5f1a61fac8d173d0997d895bfb65dc50f224abd5dd90d4251083aec'
cfg,libs,mods=inventory(ROOT);assert mods==base['modules'] and libs==base['libraries'] and cfg['defaultTargets']==base['defaultTargets']
# Do not modify the source release or its host evidence. A copied cache is optional.
ignore={'.git','__pycache__','CLEAN_HOST_LOGS'}| (set() if args.copy_cache else {'.lake'})
shutil.copytree(ROOT,W,ignore=shutil.ignore_patterns(*ignore))
new=[]
for phase in stage['integration_phases']:
    d=W/'PHASE_III'/phase
    rs=list(csv.DictReader((d/'CANDIDATE_INDEX.tsv').open(),delimiter='\t'))
    new.extend(phase+'.'+Path(f).stem for f in sorted({r['file'] for r in rs}))
assert len(new)==52 and not (set(new)&mods.keys())
# Add actual default-target module ownership and canonical export coverage.
p=W/'lakefile.toml';s=p.read_text();needle='globs = ["Phase3_0174.GenesisDtNOrientation"';assert s.count(needle)==1
p.write_text(s.replace(needle,'globs = ['+','.join(json.dumps(m) for m in new)+','+needle[len('globs = ['):]))
p=W/'tools/export/ExportDeps_All.lean';s=p.read_text();needle='def exportProjectModules : Array Name := #[\n';assert s.count(needle)==1
p.write_text(''.join(f'import {m}\n' for m in new)+s.replace(needle,needle+''.join(f'  `{m},\n' for m in new)))
cfg,libs,now=inventory(W);assert set(now)-set(mods)==set(new) and all(now[m]==v for m,v in mods.items())
p=W/'tools/export/PROJECT_MODULES.tsv'
with p.open('w') as f:
    wr=csv.DictWriter(f,fieldnames=['module','source','scope','sha256'],delimiter='\t',lineterminator='\n');wr.writeheader()
    for m,v in sorted(now.items()):wr.writerow({'module':m,**{k:v[k] for k in ('source','scope','sha256')}})
# Synchronize the lexical exporter binding at the same time as exporter registration.
idx=W/'CONTINUUM_RESEARCH/STRUCTURE_INDEX.tsv'
export=W/'tools/export/ExportDeps_All.lean'
lines=export.read_text().splitlines(); rewritten=[]; hit=0
for line in idx.read_text().splitlines():
    fields=line.split('\t')
    if fields[0]=='tools/export/ExportDeps_All.lean':
        hit+=1; fields[3]=sha(export)
        fields[5]=';'.join(str(next(i for i,t in enumerate(lines,1) if t.startswith('def '+name+' ')))+':'+name for name in ('exportProjectModules','exportKindOf'))
        line='\t'.join(fields)
    rewritten.append(line)
assert hit==1
idx.write_text('\n'.join(rewritten)+'\n')
unified=W/'CONTINUUM_RESEARCH/UNIFIED_THREAD.json'
record=json.loads(unified.read_text()); record['lexical_inventory']['sha256']=sha(idx)
unified.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
# Generate integrity binding for the pending worktree; never replace the release registry.
manifest=W/'CLEAN_MANIFEST.tsv';excluded={'.lake','.git','__pycache__','CLEAN_HOST_LOGS'}
manifest.write_text('path\tsha256\n'+''.join(f'{p.relative_to(W).as_posix()}\t{sha(p)}\n' for p in sorted(W.rglob('*')) if p.is_file() and p!=manifest and not excluded.intersection(p.relative_to(W).parts)))
clean_hashes(W);delta=plan(W,base);assert set(delta['changed'])==set(new) and set(delta['affected'])==set(new)
host=json.loads((W/'RECOVERY_EVIDENCE/HOST_0184/integration/HOST_BASELINE.json').read_text())
hostdelta=plan(W,host); expected={m for m in new if m.startswith(('Phase3_0184.','Phase3_0185.'))}
assert set(hostdelta['changed'])==expected and set(hostdelta['affected'])==expected
subprocess.run([sys.executable,'-B',str(W/'tools/host/check_staged.py')],check=True)
print(f'PREPARED {W}: {len(new)} real Lake modules, {len(now)} total. No kernel or production promotion claimed.')
