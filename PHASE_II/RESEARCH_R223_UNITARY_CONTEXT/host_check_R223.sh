#!/usr/bin/env bash
# R253: original isolated runner superseded by explicit module imports.
echo "Isolated runner superseded by PHASE_II/CONSOLIDATION_R253/host_check_R253.sh; use the original archive for historical reproduction." >&2
exit 2
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'usage: host_check_R223.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'logs outside project only' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; printf "R223 FAIL stage=%s rc=%s\n" "$STAGE" "$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=fraction_model
python3 -B PHASE_II/RESEARCH_R223_UNITARY_CONTEXT/R223_ExactSymmetry.py > "$OUT/model.log" 2>&1
STAGE=lean_hist
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R223_UNITARY_CONTEXT/R223_HistoryOrientation.lean > "$OUT/history.log" 2>&1
STAGE=lean_hermitian
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R223_UNITARY_CONTEXT/R223_HermitianHistory.lean > "$OUT/hermitian.log" 2>&1
STAGE=axioms
python3 -B PHASE_II/RESEARCH_R223_UNITARY_CONTEXT/validate_R223.py "$OUT/history.log" "$OUT/hermitian.log" > "$OUT/validate.log" 2>&1
printf 'R223 CANDIDATE ONLY PASS 4; global L2/L3 not closed.\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -maxdepth 1 -type f ! -name SHA256SUMS -printf '%f\0' | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
