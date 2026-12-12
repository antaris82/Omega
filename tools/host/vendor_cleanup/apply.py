#!/usr/bin/env python3
"""Apply the exact HOST_0200b warning cleanup to a HOST_0200 bridge worktree."""
import argparse,csv,hashlib,subprocess,tempfile
from pathlib import Path
D=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('bridge',type=Path);p.add_argument('--apply',action='store_true');a=p.parse_args();B=a.bridge.resolve()
assert __debug__
rows=list(csv.DictReader((D/'SHA256.tsv').open(),delimiter='\t'));assert len(rows)==128
sha=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
assert (B/'lakefile.toml').is_file(),B
for r in rows:
 n=r['path'];assert n.startswith(('Kinematics/','Dynamics/')) and n.endswith('.lean') and '..' not in Path(n).parts
 assert (B/n).is_file() and (B/n).resolve().is_relative_to(B)
 h=sha(B/n);assert h in (r['before_sha256'],r['after_sha256']),(n,h)
state=[sha(B/r['path'])==r['after_sha256'] for r in rows]
if all(state):print('PASS HOST_0200b cleanup already applied (128 files)');raise SystemExit(0)
assert not any(state),'Mixed baseline and candidate; use an exact clean source copy'
# Verify the full patch and all target hashes in a temporary directory before touching the host.
with tempfile.TemporaryDirectory() as t:
 T=Path(t)
 for r in rows:
  n=r['path'];(T/n).parent.mkdir(parents=True,exist_ok=True);(T/n).write_bytes((B/n).read_bytes())
 subprocess.run(['git','apply','--check',str(D/'migration.diff')],cwd=T,check=True)
 subprocess.run(['git','apply',str(D/'migration.diff')],cwd=T,check=True)
 assert all(sha(T/r['path'])==r['after_sha256'] for r in rows)
 if a.apply:
  assert all(sha(B/r['path'])==r['before_sha256'] for r in rows),'Source changed during precheck'
  for r in rows:
   n=r['path'];(B/n).write_bytes((T/n).read_bytes())
  assert all(sha(B/r['path'])==r['after_sha256'] for r in rows)
print('PASS', 'HOST_0200b cleanup applied' if a.apply else 'dry-run, exact HOST_0200b hashes', '128 files; reproduce the host build on this worktree')
