#!/usr/bin/env python3
"""Validate stable source identities and deliberately NOT the unbuilt R53 kernel proofs."""
from pathlib import Path
import json,hashlib,re,csv,tomllib,zipfile
P=Path(__file__).resolve().parents[2];D=Path(__file__).resolve().parent
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
reg=json.loads((P/'RESEARCH_REGISTRY.json').read_text()); meta=reg['research_r53_parallel']
idx=json.loads((P/'PHASE_II/CONSOLIDATION_R52/R52_INTEGRATION_INDEX.json').read_text())
assert len(reg['modules'])==1516 and meta['module_count_productive_unchanged']==1512
assert idx['new_joint_lake_status'].startswith('HOST_CONFIRMED_')
assert h(P/meta['baseline_r52_evidence_file'])==meta['baseline_r52_evidence_sha256']
with zipfile.ZipFile(P/meta['baseline_r52_evidence_file']) as z:
 assert z.testzip() is None
 assert b'Lean default kernel accepts the solution' in z.read('cnna_r52_host/lake_check.log')
candidates=json.loads((D/'R53_CANDIDATES.json').read_text())['candidates']
assert len(candidates)==5 and len({c['id'] for c in candidates})==5
assert all(c['status']=='hostgeprueft_einzeldatum_ueber_R53_review_2026_11_22' for c in candidates)
for c in candidates:
 p=P/c['file'];assert h(p)==c['sha256'] and 'STAGED' in p.parts
 s=p.read_text()
 # Test only executable source tokens: no new axioms or admissions in candidate files.
 t=re.sub(r'/\-.*?\-/','',s,flags=re.S)
 assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|Classical.choice|unsafe)\b',t),c['id']
 for imp in re.findall(r'^import (\S+)',s,re.M):
  inventory=next((m for m in reg['modules'] if m['m']==imp),None)
  assert inventory is not None,(c['id'],imp)
  assert (P/inventory['p']).exists(),imp
findings=json.loads((D/'FINDINGS.json').read_text())['items']
assert len(findings)==5
with (D/'R53_PROOF_OBLIGATIONS.tsv').open(newline='') as f: obs=list(csv.DictReader(f,delimiter='\t'))
assert len(obs)==8
for r in obs:assert r['candidate'] in {x['id'] for x in candidates}
with (P/'tools/export/PROJECT_MODULES.tsv').open(newline='') as f:mods=list(csv.DictReader(f,delimiter='\t'))
assert len(mods)==1516 and len({x['module'] for x in mods})==1516
for m in mods:assert h(P/m['source'])==m['sha256'],m['module']
cfg=tomllib.loads((P/'lakefile.toml').read_text());assert len(cfg['lean_lib'])==234
assert 'R190_R51Closure' in cfg['defaultTargets']
print('PASS R53 static prehost: 1516 source hashes, five R53 individual hostchecked candidates, 5 scoped findings, 8 obligation records, R52 host evidence verified; R54 combined build pending')
