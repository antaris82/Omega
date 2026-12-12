#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="${1:?Usage: reexport_formal_only.sh /absolute/path/to/existing/rev49_host_output}"
OUT="$(cd "$OUT" && pwd)"
case "$OUT/" in "$ROOT/"*) echo 'FAIL: external host output required';exit 1;; esac
cd "$ROOT"
# Reuses already-built OLEAN files. The generator refuses to run if any module is missing.
python3 -B CLEAN_VERIFY.py
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/check_release_invariants.py
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/test_declaration_identity.py
for f in build.log audits.log lake_check.log rev49_axioms.log environment_export.log; do
  test -s "$OUT/$f" || { echo "FAIL: missing original host evidence $f";exit 1; }
done
python3 -B PHASE_II/BLIND_CONVERGENCE_REV49/check_axiom_output.py "$OUT/rev49_axioms.log"
mkdir -p "$OUT/formal_extract"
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
echo 'PASS Rev49D canonical-owner and term-identity reexport; build a NEW Stage-1 ZIP'
