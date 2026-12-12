#!/usr/bin/env python3
"""Static fail-closed cross-check of the six newly listed productive modules."""
from pathlib import Path
import csv,json,re,tomllib,hashlib,sys
R=Path(__file__).resolve().parents[2];P=Path(__file__).resolve().parent
staged=json.loads((P/'STAGED_PROVENANCE.json').read_text())
reg=json.loads((R/'RESEARCH_REGISTRY.json').read_text());modules=reg['modules']
assert len(modules)==1478 and len({x['m'] for x in modules})==1478
new=modules[-6:]
old=[x for x in modules if x not in new]
byname={x['m']:x for x in modules}
cfg=tomllib.loads((R/'lakefile.toml').read_text())
inv={n for lib in cfg['lean_lib'] for n in lib['globs']}
assert len(inv)==1478 and inv==set(byname)
manifest=list(csv.DictReader((R/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
assert len(manifest)==1478 and {x['module'] for x in manifest}==set(byname)
exports=(R/'tools/export/ExportDeps_All.lean').read_text()
whitelist=set(re.findall(r'^  `([\w.]+),?$',exports,re.M))
assert whitelist==set(inv)
imports=set(re.findall(r'^import ([\w.]+)$',exports,re.M))
assert all(x['m'] in imports for x in new)
assert all(x['build_status']=='HOST_OFFEN' for x in new), 'unverified build promoted'
for m in new:
 p=R/m['p']; name=m['m']
 assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==m['source_sha256_rev49']
 assert staged['destination'][name]==m['p']
 assert staged['source_rev48_sha256'][next(x for x in staged['source_rev48_sha256'] if x.endswith(p.name))]==m['source_sha256_rev49']
 actual=set(re.findall(r'^import ([\w.]+)\s*$',p.read_text(),re.M))
 assert actual and {byname[x]['id'] for x in actual}==set(m['deps']),name
 assert all(byname[x]['id']<m['id'] for x in actual),(name,actual)
 for kind,decl,n in m['anchors']:
  line=p.read_text().splitlines()[n-1]
  assert re.match(r'^\s*'+kind+r'\s+'+re.escape(decl)+r'\b',line),(name,n,decl)
entries=json.loads((P/'NEW_THEOREM_ANCHORS.json').read_text())
assert len(entries)==23
for a in entries:
 assert a['module'] in {x['m'] for x in new}
 assert a['name'].rsplit('.',1)[-1] in (R/a['source_path']).read_text().splitlines()[a['line']-1]
assert reg['meta']['release_rev49']['gate']=='NOT_READY_HOST_PENDING; no Astra output can be labeled code-confirmed without fresh Lean build/exports.'
assert not (P/'HOST_ATTESTATION.json').exists(), 'never store a made-up host attestation in release sources'
print('PASS Rev49: 1,478 module inventory; 6 byte-staged module sources; 23 theorem anchors; host pending')
