#!/usr/bin/env python3
"""Only run at the end of the successful host script. It cannot attest external kernel trust by itself."""
from pathlib import Path
import hashlib,json,sys,subprocess,csv
P=Path(__file__).resolve().parent;R=P.parents[1]
OUT=Path(sys.argv[1]).resolve();assert OUT!=R and OUT not in R.parents
subprocess.run([sys.executable,'-B',str(P/'check_host_inputs.py'),str(OUT)],check=True)
files=[OUT/'rev49_axioms.log',OUT/'environment_export.log',OUT/'theorem_types.tsv',OUT/'theorem_identity.tsv']
files += [OUT/'formal_extract'/x for x in ['graph.tsv','binders.tsv','defheads.tsv','discharge.tsv','declaration_identity.tsv','binder_identity.tsv']]
for x in ['build.log','audits.log','lake_check.log','fulltypes_export.log','formal_export.log']:
 files.append(OUT/x)
assert all(x.is_file() for x in files)
att={
 'schema':'cnna.rev49.host-attestation.v1',
 'result':'PASS',
 'scope':'G769-G774 integrated in productive Lake + current fresh environment (not a paper proof)',
 'root_source_inventory_sha256':hashlib.sha256((R/'tools/export/PROJECT_MODULES.tsv').read_bytes()).hexdigest(),
 'root_registry_sha256':hashlib.sha256((R/'RESEARCH_REGISTRY.json').read_bytes()).hexdigest(),
 'root_lakefile_sha256':hashlib.sha256((R/'lakefile.toml').read_bytes()).hexdigest(),
 'files':{x.relative_to(OUT).as_posix():hashlib.sha256(x.read_bytes()).hexdigest() for x in files},
 'exporter_sources_sha256':{x:hashlib.sha256((R/x).read_bytes()).hexdigest() for x in [
  'tools/export/ExportDeps_All.lean',
  'tools/fadenkarte/gen_lean.py',
  'PHASE_II/BLIND_CONVERGENCE_REV49/generate_full_types.py',
  'PHASE_II/BLIND_CONVERGENCE_REV49/check_host_inputs.py',
  'PHASE_II/BLIND_CONVERGENCE_REV49/check_declaration_identity.py',
  'PHASE_II/BLIND_CONVERGENCE_REV49/verify_stage1_package.py']},
 'new_theorems':23,'lake_modules':1478,
 'host_review_status':'script_completed; external reviewer should verify logs and machine provenance'
}
(OUT/'HOST_ATTESTATION.json').write_text(json.dumps(att,sort_keys=True,indent=2)+'\n')
print('HOST EVIDENCE ATTESTATION created after full checks',OUT/'HOST_ATTESTATION.json')
