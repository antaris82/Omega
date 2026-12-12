#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'Usage: host_delta_R87.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; printf "FAIL %s rc=%s\n" "$STAGE" "$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=build
lake build R213_R87MetricComplexRoot > "$OUT/build.log" 2>&1
STAGE=axioms
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R87/R87_OneAudit.lean > "$OUT/axioms.log" 2>&1
STAGE=validate
python3 -B PHASE_II/CONSOLIDATION_R87/validate_R87.py "$OUT/axioms.log" > "$OUT/validate.log" 2>&1
STAGE=finish
printf 'R87 INCREMENTAL PASS: 1 target build; 1 axiom process, exactly 17 profiles\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
echo 'R87 INCREMENTAL PASS'
