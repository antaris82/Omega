#!/usr/bin/env bash
# R253: original isolated runner superseded by explicit module imports.
echo "Isolated runner superseded by PHASE_II/CONSOLIDATION_R253/host_check_R253.sh; use the original archive for historical reproduction." >&2
exit 2
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'Usage: host_check_R222.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Logs must stay outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; printf "R222 FAIL stage=%s rc=%s\n" "$STAGE" "$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=exact_model
python3 -B PHASE_II/RESEARCH_R222_HISTORY_LORENTZ/R222_HistoricalLorentzExact.py > "$OUT/exact_model.log" 2>&1
STAGE=lean
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R222_HISTORY_LORENTZ/R222_HistoricalLorentzBridge.lean > "$OUT/lean.log" 2>&1
STAGE=axioms
python3 -B PHASE_II/RESEARCH_R222_HISTORY_LORENTZ/validate_R222.py "$OUT/lean.log" > "$OUT/validate.log" 2>&1
printf 'R222 CANDIDATE HOST PASS: 19 checked axioms; full HCL Gram/matrix identities remain research goals.\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -maxdepth 1 -type f ! -name SHA256SUMS -printf '%f\0' | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
