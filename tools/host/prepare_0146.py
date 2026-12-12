#!/usr/bin/env python3
"""Prepare two successive audited promotions without modifying the registered release."""
import argparse,csv,json,re,subprocess,sys,zipfile,hashlib
from pathlib import Path
from plan_incremental import inventory,clean_hashes,plan,sha
ROOT=Path(__file__).resolve().parents[2]
assert __debug__
a=argparse.ArgumentParser(description=__doc__);a.add_argument('worktree',type=Path);a.add_argument('--copy-cache',action='store_true');args=a.parse_args()
W=args.worktree.resolve()
subprocess.run([sys.executable,'-B',str(ROOT/'tools/host/prepare_0145.py'),str(W)]+(['--copy-cache'] if args.copy_cache else []),check=True)
D=W/'NEXT_HOST_INPUT_3.0145'
# Locate current successful evidence by exact name, never from failed logs.
logs=D/'Phase3_0145_HOSTLOGS.zip'
status=json.loads((D/'INPUT_STATUS.json').read_text());assert sha(logs)==status['incoming_sha256'][logs.name]
with zipfile.ZipFile(logs) as z:
    member='Phase3_0145_HOSTLOGS/host/integration/HOST_BASELINE.json'
    base=json.loads(z.read(member));assert 'PASS' in z.read('Phase3_0145_HOSTLOGS/host/integration/HOST_PASS.txt').decode()
    (D/'HOST_BASELINE_3.0145.json').write_bytes(z.read(member))
cfg,libs,mods=inventory(W);assert mods==base['modules'] and libs==base['libraries'] and cfg['defaultTargets']==base['defaultTargets']
# All 134 previously isolated targets must be real Lake modules before the new delta.
rows=list(csv.DictReader((W/'PHASE_III/Phase3_0145/CANDIDATE_INDEX.tsv').open(),delimiter='\t'))
new=['Phase3_0145.'+Path(f).stem for f in sorted({r['file'] for r in rows})];assert len(new)==8 and len(rows)==134
p=W/'lakefile.toml';s=p.read_text();needle='globs = ["Phase3_0144.FrontOperators"';assert s.count(needle)==1
p.write_text(s.replace(needle,'globs = ['+','.join(json.dumps(m) for m in new)+','+needle[len('globs = ['):]))
p=W/'tools/export/ExportDeps_All.lean';s=p.read_text();needle='def exportProjectModules : Array Name := #[\n';assert s.count(needle)==1
p.write_text(''.join(f'import {m}\n' for m in new)+s.replace(needle,needle+''.join(f'  `{m},\n' for m in new)))
cfg,libs,now=inventory(W);assert set(now)-set(mods)==set(new) and all(now[m]==v for m,v in mods.items())
p=W/'tools/export/PROJECT_MODULES.tsv'
with p.open('w') as f:
    wr=csv.DictWriter(f,fieldnames=['module','source','scope','sha256'],delimiter='\t',lineterminator='\n');wr.writeheader()
    for m,v in sorted(now.items()):wr.writerow({'module':m,**{k:v[k] for k in ('source','scope','sha256')}})
manifest=W/'CLEAN_MANIFEST.tsv';excluded={'.lake','.git','__pycache__','CLEAN_HOST_LOGS'}
manifest.write_text('path\tsha256\n'+''.join(f'{p.relative_to(W).as_posix()}\t{sha(p)}\n' for p in sorted(W.rglob('*')) if p.is_file() and p!=manifest and not excluded.intersection(p.relative_to(W).parts)))
clean_hashes(W);delta=plan(W,base);assert set(delta['changed'])==set(new) and set(delta['affected'])==set(new)
subprocess.run([sys.executable,'-B',str(W/'tools/host/isolated_delta.py'),'order','Phase3_0146'],check=True)
print(f'PREPARED {W}: {len(new)} additional Lake modules, {len(now)} total. Canonical graph promotion and kernel checks pending.')
