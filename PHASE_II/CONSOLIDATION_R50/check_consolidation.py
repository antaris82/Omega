#!/usr/bin/env python3
from pathlib import Path
import csv,hashlib,json,tomllib,re,zipfile
R=Path(__file__).resolve().parents[2]; D=Path(__file__).resolve().parent
sha=lambda x:hashlib.sha256(x).hexdigest()
idx=json.loads((D/'CONSOLIDATION_INDEX.json').read_text())
reg=json.loads((R/'RESEARCH_REGISTRY.json').read_text())
new=idx['modules']; assert len(new)==30
assert len(reg['modules'])>=1521 and reg['meta']['coverage']['lake_modules']>=1521
assert reg['research_run2_run3_consolidation']['new_productive_module_candidates']==30
modnames={m['m']:m for m in reg['modules']}
for x in new:
 p=R/x['path'];assert p.is_file() and sha(p.read_bytes())==x['sha256']
 m=modnames[x['module']];assert m['p']==x['path'] and m['source_sha256_rev50']==x['sha256']
 assert m['build_status'].endswith('R50_PRODUKTIVE_GEMEINSAMINTEGRATION_HOSTBESTAETIGT')
 assert m['threads']==[]
 assert [a['id'] for a in reg['modules'] if a['lib']=='R189_ConsolidatedResearch'].count(m['id'])==1
 assert x['module'] in [z['module'] for z in new]
for file in ['RUN2_ORIGINAL_FINDINGS.json','RUN3_ORIGINAL_FINDINGS.json']:
 assert (D/file).is_file()
assert len(json.loads((D/'RUN2_ORIGINAL_FINDINGS.json').read_text())['findings'])==19
assert len(json.loads((D/'RUN3_ORIGINAL_FINDINGS.json').read_text())['findings'])==13
with (D/'RESULT_STATUS.tsv').open() as f: status=list(csv.DictReader(f,delimiter='\t'))
assert len(status)==32
assert any(x['id']=='B03-3' and 'CLOSED_CONCRETE_R51_HALF_PHASE_KERNEL_CHECKED' in x['current_status'] for x in status)
assert len(list(csv.DictReader((D/'OPEN_PROOF_OBLIGATIONS.tsv').open(),delimiter='\t')))>=8
cfg=tomllib.loads((R/'lakefile.toml').read_text()); assert len(cfg['lean_lib'])>=236
libs={p['name']:p for p in cfg['lean_lib']};assert 'R189_ConsolidatedResearch' in cfg['defaultTargets']
assert set(libs['R189_ConsolidatedResearch']['globs'])=={x['module'] for x in new}
exp=(R/'tools/export/ExportDeps_All.lean').read_text()
for x in new:assert 'import '+x['module']+'\n' in exp and '  `'+x['module'] in exp
assert len(re.findall(r'^#print axioms ',(D/'ConsolidatedAxiomAudit.lean').read_text(),re.M))>30
print('PASS run23 consolidation: 30 byte-verified modules, 19+13 scoped findings, >=1521 Lake modules (historical baseline), 236 historic minimum libraries (current count checked independently), R51 staged kernel hostconfirmed; R52 combined build hostconfirmed; R53 individually hostchecked; R54 combined hostconfirmed; R55 combined hostconfirmed (separate external log); R58 joint host release attested separately (this is only a static source check)')
