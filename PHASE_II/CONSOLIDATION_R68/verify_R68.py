#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,json,tomllib,re
R=Path(__file__).resolve().parents[2]; H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((R/'RESEARCH_REGISTRY.json').read_text());ms=r['modules'];assert len(ms)==1539
cfg=tomllib.loads((R/'lakefile.toml').read_text()); assert len(cfg['lean_lib'])==245
assert 'R202_R68PinnedLimits' in cfg['defaultTargets']
for m in ms[-2:]:
 p=R/m['p'];assert H(p)==m['source_sha256_rev31']==m['source_sha256_r68'];assert 'ConsolidatedR68.' in m['m']
 for kind,name,line in m['anchors']:
  assert re.search(r'^'+kind+r'\s+'+name+r'\b',p.read_text().splitlines()[line-1]),(m['m'],name)
rows=list(csv.DictReader((R/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
assert len(rows)==1539
assert {m['m'] for m in ms}=={x['module'] for x in rows}
for row in rows[-2:]: assert H(R/row['source'])==row['sha256']
imp=(R/'tools/export/ExportDeps_All.lean').read_text()
assert imp.startswith('import Lean\n')
for m in ms[-2:]:
 assert 'import '+m['m'] in imp and '  `'+m['m']+',' in imp
print('PASS R68 source/inventory 1539 modules, 245 libs, 5 new theorems; static only')
