#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,re,csv,tomllib
R=Path(__file__).resolve().parents[2]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((R/'RESEARCH_REGISTRY.json').read_text())
mods={m['m']:m for m in r['modules']}
assert len(mods)==1529==r['meta']['coverage']['lake_modules']
assert len(tomllib.loads((R/'lakefile.toml').read_text())['lean_lib'])==239
v=json.loads((R/'PHASE_II/CONSOLIDATION_R64/PROVENANCE.json').read_text())
assert v['release_base']=='R63' and v['new_lake_R196']=='NOT_RUN'
assert v['module_count']==1529 and v['libraries']==239
for name in ('CrossLimitEquivalence','HaarEnergyBridge','EnergyLimitTail'):
 f=R/'Interfaces/LocalGlobalBridge/ConsolidatedR63'/f'{name}.lean'
 prev=R/'PHASE_II/RESEARCH_R63/CANDIDATES'/f'{name}.lean'
 assert f.read_bytes()==prev.read_bytes()
 assert sha(f)==v['source_hashes'][name]
 assert mods['ConsolidatedR63.'+name]['p']==f.relative_to(R).as_posix()
assert [x['id'] for x in r['modules']]==list(range(1,1530))
with (R/'PHASE_II/CONSOLIDATION_R64/R63_R62_AXIOM_PROFILE_ACTUAL.tsv').open() as f:
 profiles=list(csv.DictReader(f,delimiter='\t'))
assert len(profiles)==12 and len({x['declaration'] for x in profiles})==12
assert all(x['status']=='R63_HOST_PASS_EXISTING_THEOREM' for x in profiles)
assert all(set(x['transitive_axioms'].split(', '))<={'propext','Quot.sound'} or x['transitive_axioms']=='none' for x in profiles)
with (R/'PHASE_II/CONSOLIDATION_R64/SOURCE_ANCHORS.tsv').open() as f:
 anchors=list(csv.DictReader(f,delimiter='\t'))
for x in anchors:
 p=R/x['path'];assert sha(p)==x['sha256']
 s=p.read_text().splitlines()[int(x['line'])-1]
 assert re.match(r'^(theorem|def|lemma)\s+'+re.escape(x['declaration'])+r'(?![A-Za-z0-9_])',s)
front=R/'PHASE_II/RESEARCH_R64/FRONTIER'
md=json.loads((front/'METADATA.json').read_text())
assert md['counts']['modules']==1526 and md['counts']['environment_constants']==33219
assert md['counts']['old_memberships']==1481 and md['counts']['frontier_rows']==6760
assert md['status']=='MECHANICAL_NOT_EDITORIALLY_APPROVED' and md['dag_acyclic']
for k,v in md['output_sha256'].items():assert sha(front/k)==v
assert md['source_sha256']['RESEARCH_REGISTRY.json']==sha(R/'RESEARCH_REGISTRY.json')
k=json.loads((R/'PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/VALIDATION_REPORT.json').read_text())
assert k['gate_status']=='NOT_READY'
print('PASS R64 static: 1529 modules/239 libraries, 12 actual R63 host axiom profiles, old 70 threads, 6760 R63 DAG frontiers; no new kernel test')
