#!/usr/bin/env bash
# R253: original isolated runner superseded by explicit module imports.
echo "Isolated runner superseded by PHASE_II/CONSOLIDATION_R253/host_check_R253.sh; use the original archive for historical reproduction." >&2
exit 2
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 2 && "$1" = /* ]] || { echo 'usage: host_check_R234.sh /absolute/logdir base|core|spectrum' >&2; exit 2; }
OUT="${1%/}"; MODE="$2"
case "$MODE" in base|core|spectrum) ;; *) exit 2;; esac
case "$OUT/" in "$ROOT/"*) echo 'output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; printf "R234 %s FAIL at %s rc=%s\n" "$MODE" "$STAGE" "$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
D=PHASE_II/RESEARCH_R234_RESPONSE_STEP
STAGE=exact_model
python3 -B "$D/R234_Exact.py" > "$OUT/model.log" 2>&1
STAGE=prepare
python3 -B "$D/prepare_R234.py" "$OUT" "$MODE" > "$OUT/prepare.log" 2>&1
STAGE=lean_candidate
timeout 1800 lake env lean -DmaxHeartbeats=10000000 "$OUT/R234_Checked.lean" > "$OUT/lean.log" 2>&1
STAGE=axiom_validation
python3 -B "$D/validate_R234.py" "$OUT" "$MODE" > "$OUT/validate.log" 2>&1
printf 'R234 %s: isolated kernel check passed. No production integration.\n' "$MODE" > "$OUT/PASS.txt"
(cd "$OUT" && find . -maxdepth 1 -type f ! -name SHA256SUMS -printf '%f\0' | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
