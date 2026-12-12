#!/usr/bin/env python3
"""Static fail-closed R72 provenance and candidate signature guard."""
import csv,hashlib,pathlib,re,json
here=pathlib.Path(__file__).resolve().parent
root=here.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=list(csv.DictReader((root/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
assert len(rows)==1542,len(rows)
for row in rows:
    p=root/row['source']
    assert p.exists() and sha(p)==row['sha256'],row['module']
assert len(set(r['module'] for r in rows))==1542
src=(here/'CANDIDATES/R73_HilbertBridges.lean').read_text()
ims=list(re.finditer(r'^import\s+',src,re.M))
assert ims and not re.search(r'^import ',src[src.find('namespace'):],re.M)
assert 'sorry' not in re.sub(r'/-!.*?-/', '',src,flags=re.S) or 'sorry' not in src.split('namespace')[1] # reviewed candidate no admits
names=re.findall(r'^#print axioms (LocalStar\.Rootless\.[A-Za-z_0-9]+)$',src,re.M)
expected=(here/'EVIDENCE/EXPECTED_THEOREMS.txt').read_text().splitlines()
assert len(names)==len(expected)==15 and names==expected and len(set(names))==15
for name in names:
    assert re.search(r'^(?:def|theorem)\s+'+re.escape(name.split('.')[-1])+r'\b',src,re.M),name
p=json.loads((here/'EVIDENCE/R72_RELEASE_PROVENANCE.json').read_text())
assert p['module_count']==1542 and p['signed_log_entries_validated']==41
print('PASS R73 static source-hash and candidate interface guard; 1542 old modules; 15 candidate profiles')
