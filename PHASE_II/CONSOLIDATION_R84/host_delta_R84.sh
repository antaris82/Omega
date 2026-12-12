#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'Usage: host_delta_R84.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"; case "$OUT/" in "$ROOT/"*) echo 'Output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight; trap 'rc=$?; echo "FAIL ${STAGE} rc=${rc}" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=build_R211
lake build R211_R84SqrtTotal > "$OUT/build_R211.log" 2>&1
STAGE=one_axiom_process
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R84/R84_OneAudit.lean > "$OUT/one_axioms.log" 2>&1
STAGE=validate
python3 -B PHASE_II/CONSOLIDATION_R84/validate_axioms.py "$OUT/one_axioms.log" > "$OUT/validate.log" 2>&1
STAGE=finish
printf '%s\n' 'R84 INCREMENTAL PASS; one build; exactly one axiom process; 15 source declarations' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
echo 'R84 INCREMENTAL PASS'
