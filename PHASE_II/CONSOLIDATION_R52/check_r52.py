#!/usr/bin/env python3
import pathlib,json,hashlib,csv,tomllib,re
P=pathlib.Path(__file__).resolve().parents[2];D=pathlib.Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
i=json.loads((D/'R52_INTEGRATION_INDEX.json').read_text());r=json.loads((P/'RESEARCH_REGISTRY.json').read_text());s=json.loads((P/'PHASE_II/RESEARCH_R51/R51_STATUS.json').read_text())
assert len(r['modules'])>=1521 and r['meta']['coverage']['lake_modules']>=1521
assert s['staged_kernel_check_status'].startswith('HOST_CHECKED_4_OF_4')
assert len(i['new_lake_modules'])==4
mods={m['m']:m for m in r['modules']}
for x in i['new_lake_modules']:
    p=P/x['source'];q=P/x['staged_source'];assert sha(p)==sha(q)==x['sha256']
    assert mods[x['module']]['source_sha256_rev52']==x['sha256']
for x in i['evidence'].values():assert sha(P/x['path'])==x['sha256']
with (P/'PHASE_II/CONSOLIDATION_R50/OPEN_PROOF_OBLIGATIONS.tsv').open() as f: o=list(csv.DictReader(f,delimiter='\t'))
with (D/'CLOSED_PROOF_OBLIGATIONS.tsv').open() as f: c=list(csv.DictReader(f,delimiter='\t'))
assert len(o)==i['remaining_open_count']-1==8 and len(c)==1 and c[0]['id']=='B03-3' and all(x['id']!='B03-3' for x in o)
with (P/'PHASE_II/CONSOLIDATION_R50/RESULT_STATUS.tsv').open() as f: st=list(csv.DictReader(f,delimiter='\t'))
assert len(st)==32 and any(x['id']=='B03-3' and 'CLOSED_CONCRETE_R51_HALF_PHASE_KERNEL_CHECKED' in x['current_status'] for x in st)
cfg=tomllib.loads((P/'lakefile.toml').read_text());assert len(cfg['lean_lib'])>=236
lib=next(x for x in cfg['lean_lib'] if x['name']=='R190_R51Closure');assert set(lib['globs'])==set(x['module'] for x in i['new_lake_modules'])
assert lib['name'] in cfg['defaultTargets']
txt=(D/'R51AxiomAudit.lean').read_text(); assert len(re.findall(r'^#print axioms ',txt,re.M))==12
print('PASS 4 staged R51 sources and corresponding R52 productive modules, 3 evidence archives, 1 discharged obligation, 8 remaining, >=1521 Lake modules (historical baseline)')
