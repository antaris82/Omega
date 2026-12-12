#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,json,re
P=Path(__file__).resolve().parents[2];D=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
f=json.loads((D/'FINDINGS.json').read_text())['items'];c=json.loads((D/'CANDIDATES.json').read_text())['candidates'];s=json.loads((D/'STATUS.json').read_text())
assert len(f)==5 and len(c)==3 and s['r54_new_staged_source_count']==3
assert len({x['id'] for x in f})==len(f)
for v in f:
 p=P/v['source'];assert p.exists() and sha(p)==v['source_sha256']
for v in c:
 p=P/v['module_path'];assert 'STAGED' in p.parts and sha(p)==v['sha256']
 text=re.sub(r'/\-.*?\-/','',p.read_text(),flags=re.S)
 assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|unsafe|Classical.choice)\b',text),v['id']
 assert len(re.findall(r'^#print axioms ',p.read_text(),re.M))==len(v['source_declarations'])>0
with (D/'R54_OBLIGATIONS.tsv').open() as x:obs=list(csv.DictReader(x,delimiter='\t'))
assert len(obs)==9
print('PASS R54 research documentation: 5 findings, 3 untested Lean candidates, 9 source-specific obligations')
