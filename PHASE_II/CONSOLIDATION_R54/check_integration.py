#!/usr/bin/env python3
from pathlib import Path
import json,hashlib,csv,tomllib,re,zipfile
P=Path(__file__).resolve().parents[2];K=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
idx=json.loads((K/'INTEGRATION_INDEX.json').read_text());reg=json.loads((P/'RESEARCH_REGISTRY.json').read_text());meta=reg['meta']['coverage']
assert len(reg['modules'])==meta['lake_modules']>=1521 and meta['libraries']>=236
assert len(idx['integrated_modules'])==4
byname={m['m']:m for m in reg['modules']}
with (P/'tools/export/PROJECT_MODULES.tsv').open() as f:inv={x['module']:x for x in csv.DictReader(f,delimiter='\t')}
assert len(inv)>=1521
lake=tomllib.loads((P/'lakefile.toml').read_text())
libs={lib['name']:lib for lib in lake['lean_lib']};assert len(libs)>=236
lib=libs['R191_R53Closure'];assert 'R191_R53Closure' in lake['defaultTargets']
assert set(lib['globs'])=={x['module'] for x in idx['integrated_modules']}
export=(P/'tools/export/ExportDeps_All.lean').read_text()
for x in idx['integrated_modules']:
 name=x['module'];p=P/x['path']; assert sha(p)==x['sha256']
 assert sha(P/x['source_reference'])==x['sha256']
 assert inv[name]['sha256']==x['sha256'] and byname[name]['source_sha256_rev31']==x['sha256']
 assert 'import '+name+'\n' in export and '  `'+name in export
h=P/idx['r53_standalone_host_confirmed']['log_path']
assert sha(h)==idx['r53_standalone_host_confirmed']['log_sha256']
with zipfile.ZipFile(h) as z:assert z.testzip() is None
cand=json.loads((P/'PHASE_II/RESEARCH_R54/CANDIDATES.json').read_text())['candidates']
assert len(cand)==3
for x in cand:
 p=P/x['module_path'];assert 'STAGED' in p.parts and sha(p)==x['sha256']
with (P/'PHASE_II/CONSOLIDATION_R50/OPEN_PROOF_OBLIGATIONS.tsv').open() as f:gap=list(csv.DictReader(f,delimiter='\t'))
with (K/'CLOSED_PROOF_OBLIGATIONS.tsv').open() as f:closed=list(csv.DictReader(f,delimiter='\t'))
assert len(gap)==8 and len(closed)==1 and closed[0]['id']=='RUN3-Q3-C'
assert len(re.findall(r'^#print axioms ',(K/'R53_CombinedAxiomAudit.lean').read_text(),re.M))==12
print('PASS R54 historical sources under R55: historical 1521 baseline, >=236 libraries, 4 hostchecked sources integrated as candidates, 3 historically staged modules (now hostchecked in R55), 12 old axiom targets, 8 older gaps; this check is only static')
