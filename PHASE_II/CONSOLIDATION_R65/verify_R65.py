#!/usr/bin/env python3
from pathlib import Path
import json,hashlib,tomllib,csv
R=Path(__file__).resolve().parents[2]
r=json.loads((R/'RESEARCH_REGISTRY.json').read_text())
mods={m['m']:m for m in r['modules']}
assert len(mods)==1531 and len(r['modules'])==1531
libs=tomllib.loads((R/'lakefile.toml').read_text())['lean_lib'];assert len(libs)==240
for n in ('EnergyDomainAddClosure','HaarRepresentableLimits'):
 p=R/'Interfaces/LocalGlobalBridge/ConsolidatedR64'/f'{n}.lean'
 q=R/'PHASE_II/RESEARCH_R64/CANDIDATES'/f'{n}.lean'
 assert p.read_bytes()==q.read_bytes()
 assert mods['ConsolidatedR64.'+n]['source_sha256_r65']==hashlib.sha256(p.read_bytes()).hexdigest()
assert [m['id'] for m in r['modules']]==list(range(1,1532))
with (R/'PHASE_II/CONSOLIDATION_R65/R64_THEOREM_AXIOMS_FROM_HOST.tsv').open() as f:
 profiles=list(csv.DictReader(f,delimiter='\t'))
assert len(profiles)==5 and all(x['transitive_axioms']=='propext, Quot.sound' for x in profiles)
print('PASS R65 static 1531 modules and 240 libraries; R64 host source copy unchanged')
