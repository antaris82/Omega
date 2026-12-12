#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || exit 2
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
trap 'rc=$?; echo "FAIL rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R88_METRIC_COMPLEX/R88C_MetricEnergyThreshold.lean > "$OUT/candidate.log" 2>&1
python3 -B PHASE_II/RESEARCH_R88_METRIC_COMPLEX/validate_R88C.py "$OUT/candidate.log" > "$OUT/validate.log" 2>&1
printf 'R88C CANDIDATE PASS\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
