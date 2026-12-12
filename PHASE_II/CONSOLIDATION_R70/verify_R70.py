#!/usr/bin/env python3
from pathlib import Path
import json,csv,hashlib,tomllib
r=Path(__file__).resolve().parents[2]
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
j=json.loads((r/'RESEARCH_REGISTRY.json').read_text());assert len(j['modules'])==1542
c=tomllib.loads((r/'lakefile.toml').read_text());assert len(c['lean_lib'])==247
assert 'R204_R70UniqueChoice' in c['defaultTargets']
a=list(csv.DictReader((r/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
assert len(a)==1542
assert (r/'tools/export/ExportDeps_All.lean').read_text().startswith('import Lean\n')
for mod in j['modules'][-2:]:
 p=r/mod['p'];assert h(p)==mod['source_sha256_r70']==mod['source_sha256_rev31']
 assert any(x['module']==mod['m'] and x['sha256']==h(p) for x in a)
 assert 'import '+mod['m'] in (r/'tools/export/ExportDeps_All.lean').read_text()
 for k,n,l in mod['anchors']:
  assert p.read_text().splitlines()[l-1].lstrip().startswith(k+' '+n)
print('PASS R70 static: 1542 modules, 247 libs, 2 host-sourced byte-exact modules')
