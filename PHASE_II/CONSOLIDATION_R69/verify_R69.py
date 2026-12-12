#!/usr/bin/env python3
from pathlib import Path
import json,csv,hashlib,tomllib,re
R=Path(__file__).resolve().parents[2];H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((R/'RESEARCH_REGISTRY.json').read_text());assert len(r['modules'])==1540
m=r['modules'][-1];assert m['m']=='ConsolidatedR69.PinnedCompleteLowerBound'
assert H(R/m['p'])==m['source_sha256_rev31']==m['source_sha256_r69']
for k,n,l in m['anchors']:
 assert re.search('^'+k+r'\s+'+n+r'\b', (R/m['p']).read_text().splitlines()[l-1])
c=tomllib.loads((R/'lakefile.toml').read_text());assert len(c['lean_lib'])==246
assert 'R203_R69PinnedLowerBound' in c['defaultTargets']
rows=list(csv.DictReader((R/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
assert len(rows)==1540 and rows[-1]['module']==m['m'] and rows[-1]['sha256']==H(R/m['p'])
s=(R/'tools/export/ExportDeps_All.lean').read_text();assert s.startswith('import Lean\n')
assert 'import '+m['m'] in s and '  `'+m['m']+',' in s
print('PASS R69 static 1540 modules, 246 libs; one imported hostverified source, five candidate theorems')
