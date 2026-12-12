#!/usr/bin/env bash
# R253: original isolated runner superseded by explicit module imports.
echo "Isolated runner superseded by PHASE_II/CONSOLIDATION_R253/host_check_R253.sh; use the original archive for historical reproduction." >&2
exit 2
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'usage: host_check_R226.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; printf "R226 FAIL at %s rc=%s\n" "$STAGE" "$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=exact_model
python3 -B PHASE_II/RESEARCH_R225_P55_SPECTRAL_IDEMPOTENTS/R225_P55SpectralProjectors_exact.py > "$OUT/model.log" 2>&1
python3 -B PHASE_II/RESEARCH_R226_P55_SPECTRAL_PROJECTORS/R226_check_polynomials.py > "$OUT/polynomials.log" 2>&1
STAGE=lean_candidate
python3 -B PHASE_II/RESEARCH_R226_P55_SPECTRAL_PROJECTORS/prepare_R226.py "$OUT/R226_Combined.lean"
lake env lean -DmaxHeartbeats=0 "$OUT/R226_Combined.lean" > "$OUT/lean.log" 2>&1
STAGE=axiom_validation
python3 -B PHASE_II/RESEARCH_R226_P55_SPECTRAL_PROJECTORS/validate_R226.py "$OUT/lean.log" > "$OUT/validate.log" 2>&1
printf 'R226 combined R224/R225/R226: 39 allowed profiles; restricted P55 coordinate/projector laws, no global J squared claimed.\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -maxdepth 1 -type f ! -name SHA256SUMS -printf '%f\0' | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
