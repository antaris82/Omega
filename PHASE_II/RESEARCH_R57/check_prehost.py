#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,re,csv,subprocess,sys
P=Path(__file__).resolve().parents[2];D=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((P/'RESEARCH_REGISTRY.json').read_text())
assert len(r['modules'])>=1521 and r['meta']['coverage']['lake_modules']>=1521
assert r['research_r57_parallel']['kernel_status']=='R57_STANDALONE_7_OF_7_AND_R57C_COMPOSITION_HOST_CHECKED'
assert len(r['research_r57_parallel'])>=10
assert len(json.loads((D/'FINDINGS.json').read_text())['items'])==6
with (D/'OPEN_PROOF_OBLIGATIONS.tsv').open() as f:
 assert len(list(csv.DictReader(f,delimiter='\t')))==7
j=json.loads((D/'CANDIDATES.json').read_text())['candidates'];assert len(j)==1
c=j[0];p=P/c['source'];assert sha(p)==c['sha256']
s=p.read_text();imports=re.findall(r'^import ([\w.]+)$',s,re.M)
assert imports==c['imports'],imports
modnames={m['m'] for m in r['modules']};assert set(imports)<=modnames
assert re.findall(r'^#print axioms ([\w.]+)$',s,re.M)==c['theorems']
for t in c['theorems']:
 assert re.search(r'^theorem '+re.escape(t.split('.')[-1])+r'\b',s,re.M),t
for d in c['definitions']:
 assert re.search(r'^def '+re.escape(d)+r'\b',s,re.M),d
for bad in ('sorry','admit','native_decide','classical','axiom'):
 code='\n'.join(l for l in s.splitlines() if not l.lstrip().startswith('--') and not l.lstrip().startswith('#print'))
 assert not re.search(r'\b'+bad+r'\b',code,re.I),(bad,p)
with (D/'REVIEW_SUPERSESSIONS.tsv').open() as f:
 rows=list(csv.DictReader(f,delimiter='\t'))
assert len(rows)==1
old=P/rows[0]['old_source'];assert sha(old)==rows[0]['old_sha256']
assert 'theorem r56_actualOmegaStar_offdiag' in old.read_text()
assert 'hselection : C.terminals.memB = dropB v' in old.read_text()
assert 'hterm : ∀ w, InL w C.terminals.list' in old.read_text()
print('PASS R57 static review: genuine R56 source collision, 7 matching theorem queries, 6 findings, 7 explicit obligations; R57/R57C externally kernelchecked; R58 combined hostconfirmed externally, not retested by this prehost check')
