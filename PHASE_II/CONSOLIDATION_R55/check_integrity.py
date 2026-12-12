#!/usr/bin/env python3
import pathlib,json,hashlib,csv,tomllib,re,zipfile
P=pathlib.Path(__file__).resolve().parents[2];K=pathlib.Path(__file__).resolve().parent;D=P/'PHASE_II/RESEARCH_R55'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
j=json.loads((K/'INTEGRATION_INDEX.json').read_text());r=json.loads((P/'RESEARCH_REGISTRY.json').read_text())
assert len(r['modules'])>=1521 and r['meta']['coverage']['lake_modules']>=1521 and r['meta']['coverage']['libraries']>=236
c=tomllib.loads((P/'lakefile.toml').read_text());assert len(c['lean_lib'])>=236 and 'R192_R54CoverAndChoice' in c['defaultTargets']
lib=next(x for x in c['lean_lib'] if x['name']=='R192_R54CoverAndChoice')
assert set(lib['globs'])=={x['module'] for x in j['modules']}
rmods={x['m']:x for x in r['modules']}
with (P/'tools/export/PROJECT_MODULES.tsv').open() as f:rows={x['module']:x for x in csv.DictReader(f,delimiter='\t')}
assert len(rows)>=1521
exp=(P/'tools/export/ExportDeps_All.lean').read_text()
for item in j['modules']:
 name=item['module'];p=P/item['source'];assert sha(p)==item['source_sha256']
 assert rows[name]['sha256']==item['source_sha256']
 assert rmods[name]['source_sha256_rev55']==item['source_sha256']
 assert 'import '+name+'\n' in exp and '  `'+name in exp
# Host input sha validates exact logs; no claims about additional user-uploaded files.
h=P/'PHASE_II/CONSOLIDATION_R55/EVIDENCE/CLEAN_HOST_LOGS_R54_CLAUDE.zip'
assert sha(h)==j['host_logs_sha256']
with zipfile.ZipFile(h) as z:assert z.testzip() is None
assert len(j['axiom_targets'])==24
assert len(re.findall(r'^#print axioms ',(K/'R55_24AxiomAudit.lean').read_text(),re.M))==24
fs=json.loads((D/'FINDINGS.json').read_text());assert len(fs['items'])==12
obj=json.loads((D/'PB_GATE_STATUS.json').read_text());assert len(obj['tasks'])==15
for stem in ['R55PB01DepthNoDigits','R55PB04CylinderEntourages','R55PB11DistanceToResponse']:
 x=D/'STAGED'/f'{stem}.lean';assert x.is_file()
 for bad in ['sorry','admit','native_decide','Classical.choice']:
  assert bad not in x.read_text(),(stem,bad)
with (D/'OPEN_PROOF_OBLIGATIONS.tsv').open() as f: assert len(list(csv.DictReader(f,delimiter='\t')))==13
import subprocess,sys
subprocess.run([sys.executable,'-B',str(D/'check_source_anchors.py')],check=True)
print('PASS R55 static provenance: historical 1521 source baseline, >=236 libraries; 3 exact R54 sources, 24 axiom audit targets, 12 findings and 15 PB gates. R55 joint kernel hostconfirmed in external R55 log, not rerun by this static verifier.')
