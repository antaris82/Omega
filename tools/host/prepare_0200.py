#!/usr/bin/env python3
import argparse,csv,json,shutil,sys,subprocess
from pathlib import Path
from plan_incremental import ROOT,clean_hashes,inventory,plan,sha
assert __debug__
a=argparse.ArgumentParser(description='Prepare a six-module native integration and separate classical Lake target');a.add_argument('worktree',type=Path);a.add_argument('--copy-cache',action='store_true');args=a.parse_args();W=args.worktree.resolve()
assert not W.exists() and W!=ROOT and ROOT not in W.parents
clean_hashes(ROOT);base=json.loads((ROOT/'RECOVERY_EVIDENCE/HOST_0199R/run/integration/HOST_BASELINE.json').read_text());cfg,libs,mods=inventory(ROOT);
if mods!=base['modules']:
 raise SystemExit('This historical registration helper requires the exact 0199R pre-integration source inventory. HOST_0200 is already registered; use full_0200_verification.sh.')
ignore={'.git','__pycache__','CLEAN_HOST_LOGS'}| (set() if args.copy_cache else {'.lake'})
shutil.copytree(ROOT,W,ignore=shutil.ignore_patterns(*ignore))
ms=['Phase3_0200.'+f.stem for f in sorted((ROOT/'PHASE_III/Phase3_0200').glob('*.lean'))];assert len(ms)==6;p=W/'lakefile.toml';s=p.read_text();needle='globs = ["Phase3_0199.GenesisFoilAdjacentTransport"';assert s.count(needle)==1;p.write_text(s.replace(needle,'globs = ['+','.join(json.dumps(m) for m in ms)+','+needle[len('globs = ['):],1))
p=W/'tools/export/ExportDeps_All.lean';s=p.read_text();needle='def exportProjectModules : Array Name := #[\n';assert s.count(needle)==1;p.write_text(''.join('import '+m+'\n' for m in ms)+s.replace(needle,needle+''.join('  `'+m+',\n' for m in ms),1))
cfg,libs,now=inventory(W);assert set(now)-set(mods)==set(ms) and all(now[n]==v for n,v in mods.items())
p=W/'tools/export/PROJECT_MODULES.tsv'
with p.open('w') as f:
 wr=csv.DictWriter(f,fieldnames=['module','source','scope','sha256'],delimiter='\t',lineterminator='\n');wr.writeheader()
 for n,v in sorted(now.items()):wr.writerow({'module':n,**{k:v[k] for k in ('source','scope','sha256')}})
# Existing lexical binding follows the new exporter only; current 0199R evidence stays scoped to 2457.
idx=W/'CONTINUUM_RESEARCH/STRUCTURE_INDEX.tsv';exp=W/'tools/export/ExportDeps_All.lean';lines=exp.read_text().splitlines();result=[];hit=0
for line in idx.read_text().splitlines():
 fields=line.split('\t')
 if fields[0]=='tools/export/ExportDeps_All.lean':
  hit+=1;fields[3]=sha(exp);fields[5]=';'.join(str(next(i for i,t in enumerate(lines,1) if t.startswith('def '+name+' ')))+':'+name for name in ('exportProjectModules','exportKindOf'));line='\t'.join(fields)
 result.append(line)
assert hit==1;idx.write_text('\n'.join(result)+'\n');p=W/'CONTINUUM_RESEARCH/UNIFIED_THREAD.json';v=json.loads(p.read_text());v['lexical_inventory']['sha256']=sha(idx);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
B=W/'CONTINUUM_RESEARCH/MATHLIB_BRIDGE';p=B/'lakefile.toml';s=p.read_text();needle='defaultTargets = ["Kinematics", "Dynamics", "Bridge"]';assert s.count(needle)==1;p.write_text(s.replace(needle,'defaultTargets = ["Kinematics", "Dynamics", "Bridge", "FoilCandidate"]')+'\n[[lean_lib]]\nname = "FoilCandidate"\nglobs = ["FoilCandidate.+"]\n')
(W/'INTEGRATION_PENDING_0200.md').write_text('''# Integration candidate 0200\n\nSix new native Lake modules and nine downstream comparison modules are registered in this worktree only. The 0199R global evidence and registry remain frozen at 2457 modules until a successful incremental audit and registry delta merge. Do not interpret the historical CLEAN_VERIFY failure as a mathematical failure or use it to claim this worktree is a release.\n\nRun `bash tools/host/host_incremental.sh /absolute/fresh/output --baseline RECOVERY_EVIDENCE/HOST_0199R/run/integration/HOST_BASELINE.json --premises --graph`. Then build `FoilCandidate` in the downstream Lake project and run the complete downstream audit with `--foil`. Return the fresh host evidence before promoting the registry.\n''')
manifest=W/'CLEAN_MANIFEST.tsv';excluded={'.lake','.git','__pycache__','CLEAN_HOST_LOGS'};manifest.write_text('path\tsha256\n'+''.join(f'{p.relative_to(W).as_posix()}\t{sha(p)}\n' for p in sorted(W.rglob('*')) if p.is_file() and p!=manifest and not excluded.intersection(p.relative_to(W).parts)))
clean_hashes(W);delta=plan(W,base);assert delta['changed']==delta['affected']==ms
subprocess.run([sys.executable,'-B',str(W/'tools/host/check_staged.py')],check=True)
print('PREPARED 2463-module integration worktree; exactly six native module delta. No new kernel claim.')
