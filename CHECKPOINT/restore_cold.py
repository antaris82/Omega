#!/usr/bin/env python3
import argparse,csv,hashlib,zipfile,io
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
root=Path(__file__).resolve().parents[1];out=a.out.resolve()
assert __debug__ and out!=root and root not in out.parents and not out.exists()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(a.archive.read_bytes())==(root/'CHECKPOINT/COLD_ARCHIVE.sha256').read_text().split()[0]
index=(root/'CHECKPOINT/COLD_INDEX.tsv').read_bytes()
with zipfile.ZipFile(a.archive) as z:
 assert z.testzip() is None and z.read('INDEX.tsv')==index
 rows=list(csv.DictReader(io.StringIO(index.decode()),delimiter='\t'));assert len({r['path'] for r in rows})==len(rows)
 for r in rows:
  b=z.read(r['member']);assert len(b)==int(r['size']) and sha(b)==r['sha256']
  rel=Path(r['path']);assert not rel.is_absolute() and '..' not in rel.parts
 out.mkdir()
 for r in rows:
  target=out/r['path'];target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(z.read(r['member']))
 print('PASS restored',len(rows),'original paths to',out)
