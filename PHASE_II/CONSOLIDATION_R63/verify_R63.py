#!/usr/bin/env python3
"""R63 current-inventory and provenance-only check; NOT a kernel test."""
from pathlib import Path
import hashlib,json,collections,csv,tomllib,re
R=Path(__file__).resolve().parents[2]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((R/'RESEARCH_REGISTRY.json').read_text())
assert r['meta']['coverage']['lake_modules']>=1526
assert r['meta']['coverage']['libraries']>=238
assert len(r['modules'])>=1526
assert len({m['m'] for m in r['modules']})>=1526
p=json.loads((R/'PHASE_II/CONSOLIDATION_R63/PROVENANCE.json').read_text())
assert p['status']=='R195_JOINT_HOST_CONFIRMED' and p['last_joint_green']=='R63' # external R63 release evidence
manifest={x['m']:x for x in r['modules']}
for obj in r['research_r63_integration']['new_modules']:
 m=manifest[obj['module']];assert m['p']==obj['source']
 assert sha(R/obj['source'])==obj['sha256']==m['source_sha256_r63']
 if obj['module'].endswith('EnergyLimitCross'):
  assert sha(R/obj['source'])==sha(R/'PHASE_II/RESEARCH_R62/CANDIDATES/EnergyLimitCross.lean')
 else:
  assert sha(R/obj['source'])==sha(R/'PHASE_II/RESEARCH_R62/CANDIDATES/ThreeChildrenTriangle.lean')
assert len(tomllib.loads((R/'lakefile.toml').read_text())['lean_lib'])>=238
for x in p['source_hashes']:
 assert (R / ('PHASE_II/RESEARCH_R63/CANDIDATES/'+x+'.lean' if x in ['CrossLimitEquivalence','HaarEnergyBridge','EnergyLimitTail'] else 'Interfaces/LocalGlobalBridge/ConsolidatedR62/'+x+'.lean')).is_file()
assert all('ConsolidatedR62.' in x['module'] for x in r['research_r63_integration']['new_modules'])
rows=list(csv.DictReader((R/'PHASE_II/CONSOLIDATION_R63/SOURCE_ANCHORS.tsv').open(),delimiter='\t'))
assert len(rows)==12
for x in rows:
 src=R/x['path'];assert sha(src)==x['sha256']
 line=src.read_text().splitlines()[int(x['line'])-1]
 assert re.match(r'^(def|theorem)\s+'+re.escape(x['declaration'])+r'(?![a-zA-Z_0-9])',line)
assert len(list(csv.DictReader((R/'PHASE_II/CONSOLIDATION_R63/R62_AXIOMPROFILES.tsv').open(),delimiter='\t')))==7
k=json.loads((R/'PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/VALIDATION_REPORT.json').read_text())
assert k['gate_status']=='NOT_READY'
print('PASS R63 historical anchored modules >=1526, libraries >=238, 12 source anchors, 7 externally reported axiom profiles; editorial NOT_READY; this static script does not execute the Lean kernel')
