#!/usr/bin/env bash
# Fail-closed R59 full environment/binder/T-V export. Run at project root or by absolute path.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
OUT="${1:?Usage: bash PHASE_II/CONSOLIDATION_R59/host_export_r59.sh /absolute/outside/project}"
OUT="$(mkdir -p "$OUT" && cd "$OUT" && pwd)"
case "$OUT/" in "$ROOT/"*) echo 'FAIL: output must be outside project root' >&2; exit 4;; esac
command -v lake >/dev/null || { echo 'FAIL: Lake missing; no kernel export' >&2; exit 11; }
command -v lean >/dev/null || { echo 'FAIL: Lean missing; no kernel export' >&2; exit 11; }
python3 - "$ROOT" <<'PY_CHECK'
import csv,pathlib,sys
r=pathlib.Path(sys.argv[1]); rows=list(csv.DictReader((r/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
assert len(rows)==1521 and len({v['module'] for v in rows})==1521
missing=[x['module'] for x in rows if not (r/'.lake/build/lib/lean'/pathlib.Path(x['module'].replace('.','/')+'.olean')).exists()]
assert not missing, f'FAIL CLOSED: {len(missing)} OLEAN modules missing: {missing[:12]}'
print('PASS 1521 .olean source inventory')
PY_CHECK
lake env lean --version > "$OUT/lean_version.log" 2>&1
grep -q 'Lean (version 4.35.0' "$OUT/lean_version.log" || { cat "$OUT/lean_version.log"; echo 'FAIL incorrect Lean version' >&2; exit 12; }
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify.log" 2>&1
lake env lean -DmaxHeartbeats=0 tools/export/ExportDeps_All.lean > "$OUT/environment.tsv" 2> "$OUT/environment.err"
python3 -B tools/export/check_export.py "$OUT/environment.tsv" > "$OUT/environment_check.log" 2>&1
bash tools/fadenkarte/run.sh "$OUT/fadenkarte" > "$OUT/fadenkarte_run.log" 2>&1
python3 tools/fadenkarte/convergence_gate.py "$ROOT" "$OUT/fadenkarte/fadenkarte" "$OUT/convergence" > "$OUT/convergence_gate.log" 2>&1
python3 -B PHASE_II/CONVERGENCE_AUDIT_REV39/test_fadenkarte_synthetic.py > "$OUT/synthetic_regression.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py build > "$OUT/knowledge_build.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$OUT/knowledge_validate.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py > "$OUT/knowledge_regression.log" 2>&1
python3 - "$OUT" <<'PY_RESULTS'
from pathlib import Path
import csv,hashlib,json,sys
out=Path(sys.argv[1]); required=['environment.tsv','fadenkarte/graph.tsv','fadenkarte/declaration_identity.tsv','fadenkarte/binder_identity.tsv','fadenkarte/binders.tsv','fadenkarte/heads.tsv','fadenkarte/defheads.tsv','fadenkarte/discharge.tsv','fadenkarte/fadenkarte/FADENKARTE.json','fadenkarte/fadenkarte/ABDECKUNG.json','convergence/CONVERGENCE_GATE.json']
missing=[p for p in required if not (out/p).is_file()]
assert not missing,('FAIL missing genuine export artifacts',missing)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
json.dump({'schema':'cnna.r59.host-export-result.v1','checks':'PASSED_ALL_COMPLETED_COMMANDS','output_files':{p:sha(out/p) for p in required},'editorial_gate':'NOT_READY_UNLESS_SEPARATELY_REVIEWED'},(out/'EXPORT_SHA256.json').open('w'),indent=2)
print('PASS technical R59 environment+fadenkarte export; NO EDITORIAL APPROVAL')
PY_RESULTS
