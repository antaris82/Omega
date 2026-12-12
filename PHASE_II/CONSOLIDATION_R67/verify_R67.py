#!/usr/bin/env python3
from pathlib import Path
import csv,json,hashlib,re,tomllib,zipfile
R=Path(__file__).resolve().parents[2]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
reg=json.loads((R/'RESEARCH_REGISTRY.json').read_text())
assert len(reg['modules'])==1537
cfg=tomllib.loads((R/'lakefile.toml').read_text())
assert len(cfg['lean_lib'])==244
assert {'R200_R66TruncationLinear','R201_R67CompletenessSandwich'} <= set(cfg['defaultTargets'])
items=reg['modules'][-2:]
assert [x['m'] for x in items]==['ConsolidatedR66.TruncationCarrierLinearClosure','ConsolidatedR67.HaarCompletenessSandwich']
source_pairs=['PHASE_II/RESEARCH_R66/CANDIDATES/TruncationCarrierLinearClosure.lean','PHASE_II/RESEARCH_R67/CANDIDATES/PinnedLimitRepresentationCriterion.lean']
assert (R/items[0]['p']).read_bytes()==(R/source_pairs[0]).read_bytes()
for x in items: assert sha(R/x['p'])==x['source_sha256_r67']==x['source_sha256_rev31']
exp=(R/'tools/export/ExportDeps_All.lean').read_text().splitlines()
assert exp[0]=='import Lean'
for x in items:
 assert 'import '+x['m'] in exp and '  `'+x['m']+',' in exp
rows=list(csv.DictReader((R/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
assert len(rows)==1537
for x in items: assert any(z['module']==x['m'] and z['sha256']==x['source_sha256_r67'] for z in rows)
print('PASS R67 static exact sources, 1537 module inventory, 244 libraries, exporter import order; new R67D not kernel-tested')
