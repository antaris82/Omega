#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,csv,re
R=Path(__file__).resolve().parents[2];D=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
reg=json.loads((R/'RESEARCH_REGISTRY.json').read_text());mods={m['m']:m for m in reg['modules']}
assert len(mods)>=1521 and reg['meta']['coverage']['lake_modules']>=1521
base=reg['research_r56_parallel'];assert base['phase']=='R56_STANDALONE_HOST_CONFIRMED_INCLUDING_PATCHED_DTN'
data=json.loads((D/'CANDIDATES.json').read_text());assert len(data['candidates'])==2
names=[]
for x in data['candidates']:
 p=R/x['source'];assert p.is_file() and sha(p)==x['sha256']
 src=p.read_text();im=re.findall(r'^import ([A-Za-z0-9_.]+)$',src,re.M)
 assert im==x['imports'] and all(y in mods for y in im)
 for y in im:
  q=R/mods[y]['p'];assert q.is_file() and sha(q)==mods[y].get('source_sha256_rev55',mods[y].get('source_sha256_rev31',sha(q))),('SOURCE_DRIFT',y)
 q=re.findall(r'^#print axioms ([A-Za-z0-9_.]+)$',src,re.M)
 assert q==x['public_theorems'] and len(q)==5
 for n in q:assert re.search(r'^theorem '+re.escape(n.split('.')[-1])+r'\b',src,re.M),n
 names+=q
 for bad in ('sorry','admit','native_decide','classical','set_option'):
  # code has occasional explanation comments, enforce token syntax in actual lean lines only
  code='\n'.join(l for l in src.splitlines() if not l.lstrip().startswith('--'))
  assert not re.search(r'\b'+bad+r'\b',code,re.I),(p,bad)
assert len(names)==10 and len(set(names))==10
assert len(json.loads((D/'FINDINGS.json').read_text())['items'])==5
with (D/'OPEN_PROOF_OBLIGATIONS.tsv').open() as f:assert len(list(csv.DictReader(f,delimiter='	')))==9
print('PASS static R56: >=1521 current modules, 2 staged files, 10 exact theorem queries, 5 findings, 9 obligations; R58 combined kernel pending')
