#!/usr/bin/env python3
import argparse,csv,hashlib,zipfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('path');p.add_argument('output',type=Path);a=p.parse_args()
if a.output.exists():raise SystemExit('Refusing overwrite')
with zipfile.ZipFile(a.archive) as z:
 rows=list(csv.DictReader(z.read('PATHS.tsv').decode().splitlines(),delimiter='\t'));matches=[r for r in rows if r['path']==a.path]
 if len(matches)!=1:raise SystemExit('Path not found or ambiguous')
 r=matches[0];b=z.read(r['target']);assert hashlib.sha256(b).hexdigest()==r['sha256'] and len(b)==int(r['size'])
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_bytes(b)
