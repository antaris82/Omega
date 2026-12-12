#!/usr/bin/env python3
from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
x=json.loads((D/'R51_STATUS.json').read_text())
for e in x['claims']:
 p=D/e['file'].split('RESEARCH_R51/',1)[-1]
 assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==e['sha256'],e['id']
 t=p.read_text()
 for bad in ('sorry','admit','native_decide','Classical.choice'):
  assert bad not in t,(e['id'],bad)
assert len(x['claims'])==4
print('PASS R51 4 staged candidates hashed, no sorry/admit; this is not a Lean build')
