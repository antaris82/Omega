#!/usr/bin/env python3
import csv, hashlib, json, re, sys, tomllib
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sub=root/'PHASE_II/RESEARCH_R71'
js=json.loads((root/'RESEARCH_REGISTRY.json').read_text())
assert len(js['modules'])==1542 and len(js['threads'])==70
assert sum(len(t['modules']) for t in js['threads'])==1481
cfg=tomllib.loads((root/'lakefile.toml').read_text())
assert len(cfg['lean_lib'])==247
assert js['research_r71_haar_bestand']['new_public_theorems_kernel_tested']==0
bundle=json.loads((sub/'HILBERT_BUENDEL_R71.json').read_text())
assert len(bundle['all_6_G551_to_G556'])==6 and bundle['is_new_registry_thread'] is False
modules={m['m']:m for m in js['modules']}
for v in bundle['all_6_G551_to_G556']:
    p=root/v['path']; sha=hashlib.sha256(p.read_bytes()).hexdigest()
    assert sha==v['sha256']
    assert modules[v['module']]['p']==v['path']
rows=list(csv.DictReader((sub/'EVIDENCE/G551_G556_QUELLANKER.tsv').open(),delimiter='\t'))
assert len(rows)==62
for row in rows:
    s=(root/row['source']).read_text().splitlines()
    text=s[int(row['line'])-1]
    assert re.match(r'^(?:def|theorem|abbrev|structure|inductive)\s+'+re.escape(row['declaration'])+r'\b',text)
    assert hashlib.sha256((root/row['source']).read_bytes()).hexdigest()==row['sha256']
vs=list(csv.DictReader((sub/'EVIDENCE/G551_G556_DIREKTE_V_KANTEN_R67.tsv').open(),delimiter='\t'))
assert len(vs)==143
names={'LocalStar.Rootless.'+r['declaration'] for r in rows}
assert all(r['consumer'] in names and r['prerequisite'] in names and r['kind']=='V' for r in vs)
assert len({(r['consumer'],r['prerequisite']) for r in vs})==143
p=sub/'CANDIDATES/R71C_OneEdgeReuse.lean';code=p.read_text()
for name in ('r71G282Unit','r71G282Unit_edgeDrop','r71G282Unit_eq_r67C_U0'):
    assert name in code
for forbidden in ('sorry','admit','native_decide','Classical.choice','import Mathlib'):
    assert forbidden not in code
assert not any(m['m'].endswith('R71C_OneEdgeReuse') for m in js['modules'])
prov=json.loads((sub/'PROVENIENZ_R71.json').read_text())
assert prov['last_full_release']=='R67'
assert prov['r67_graph_not_current_for_R70']
print('PASS R71 static source review: 1542 unchanged Lake modules, 247 libs, 70 legacy threads, 1481 memberships, 62 G551-G556 anchors, 143 R67 V edges, candidate excluded')
