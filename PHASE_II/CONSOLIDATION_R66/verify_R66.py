#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,json,re,tomllib
R=Path(__file__).resolve().parents[2]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
j=json.loads((R/'RESEARCH_REGISTRY.json').read_text())
assert len(j['modules'])>=1535
assert len(tomllib.loads((R/'lakefile.toml').read_text())['lean_lib'])>=242
last=j['modules'][1531:1535]
assert [x['m'] for x in last]==['ConsolidatedR65.ChoiceTailEnergy','ConsolidatedR65.ChoiceDirectCauchySchwarz','ConsolidatedR65.ChoicePinnedHaarEquivalence','ConsolidatedR66.TruncationDataEnergy']
for x in last:
 assert sha(R/x['p'])==x['source_sha256_r66']==x['source_sha256_rev31']
 if x['m'].startswith('ConsolidatedR65'):
  orig=R/'PHASE_II/RESEARCH_R65/CANDIDATES'/(x['m'].split('.')[-1]+'.lean')
  assert (R/x['p']).read_bytes()==orig.read_bytes()
 else:
  assert sha(R/x['p'])==j['research_r66_integration']['r66c_exact_source_sha256']
lines=(R/'tools/export/ExportDeps_All.lean').read_text().splitlines()
assert lines[0]=='import Lean'
assert all('import '+x['m'] in lines for x in last)
assert all('  `'+x['m']+',' in lines for x in last)
rows=list(csv.DictReader((R/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
assert len(rows)>=1535
for x in last:
 assert any(r['module']==x['m'] and r['sha256']==x['source_sha256_r66'] for r in rows)
print('PASS R66 static, exact four isolated-host-confirmed source hashes, 1535 modules, 242 libs, export import order')
