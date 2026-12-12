#!/usr/bin/env bash
# Invoke from a host with the project toolchain and enough resources. Do not write host PASS into sources.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="${1:?Usage: host_integrate_and_export.sh /absolute/output/outside/project}"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
case "$OUT/" in "$ROOT/"*) echo 'FAIL: output must be outside the project';exit 1;; esac
cd "$ROOT"
python3 -B CLEAN_VERIFY.py
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/check_release_invariants.py
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/test_declaration_identity.py
# Integration must actually elaborate against the combined current source and Lake DAG.
lake build R87_GaugeAndGreen 2>&1 | tee "$OUT/build_target.log"
lake build 2>&1 | tee "$OUT/build.log"
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit 2>&1 | tee "$OUT/audits.log"
lake check 2>&1 | tee "$OUT/lake_check.log"
lake env lean -DmaxHeartbeats=0 PHASE_II/BLIND_CONVERGENCE_REV49/Rev49AxiomProbe.lean > "$OUT/rev49_axioms.log" 2>&1
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/check_axiom_output.py "$OUT/rev49_axioms.log"
lake env lean -DmaxHeartbeats=0 tools/export/ExportDeps_All.lean > "$OUT/environment_export.log" 2>&1
python3 -B tools/export/check_export.py "$OUT/environment_export.log"
mkdir -p "$OUT/formal_extract"
# Existing full direct type+proof reference graph and binders from the Lean environment.
# Never run the older Rev40 taxonomy classifier here: it assumes 1,472 modules and imports the editorial taxonomy.
# Stage 1 must use only uncurated, all-current-module Lean-environment graph and binder readers.
python3 -B tools/fadenkarte/gen_lean.py "$ROOT" "$OUT/formal_extract" > "$OUT/formal_export.log" 2>&1
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/uncap_current_binders.py "$OUT/formal_extract/Klass.lean" >> "$OUT/formal_export.log" 2>&1
for file in DepGraph Klass Discharge; do
  lake env lean -DmaxHeartbeats=0 "$OUT/formal_extract/$file.lean" >> "$OUT/formal_export.log" 2>&1
done
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/generate_full_types.py "$OUT/fulltypes_build"
lake env lean -DmaxHeartbeats=0 "$OUT/fulltypes_build/FullTypes.lean" > "$OUT/fulltypes_export.log" 2>&1
cp "$OUT/fulltypes_build/theorem_types.tsv" "$OUT/theorem_types.tsv"
cp "$OUT/fulltypes_build/theorem_identity.tsv" "$OUT/theorem_identity.tsv"
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/check_host_inputs.py "$OUT"
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/prepare_host_attestation.py "$OUT"
echo 'PASS REV49D CANONICAL-OWNER AND TERM-IDENTITY EXPORT'
