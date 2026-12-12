#!/usr/bin/env python3
"""Restore editorial originals into a NEW, separate directory; never overwrite the project."""
import argparse, csv, hashlib, io, zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('destination',type=Path);a=p.parse_args()
root=Path(__file__).resolve().parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(a.archive.read_bytes())==(root/'docs/EDITORIAL_ARCHIVE.sha256').read_text().split()[0]
assert not a.destination.exists(), 'Choose a new destination directory'
with zipfile.ZipFile(a.archive) as z:
    index=z.read('EDITORIAL_ARCHIVE_INDEX.tsv');assert index==(root/'docs/EDITORIAL_ARCHIVE_INDEX.tsv').read_bytes()
    rows=list(csv.DictReader(io.StringIO(index.decode()),delimiter='\t'))
    seen=set()
    for r in rows:
        name=Path(r['original_path']);assert not name.is_absolute() and '..' not in name.parts and name not in seen;seen.add(name)
        assert r['object']=='objects/'+r['sha256'];b=z.read(r['object']);assert len(b)==int(r['bytes']) and sha(b)==r['sha256']
    a.destination.mkdir(parents=True)
    for r in rows:
        dst=a.destination/r['original_path'];dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(z.read(r['object']))
        assert sha(dst.read_bytes())==r['sha256']
print('PASS restored',len(rows),'original paths')
