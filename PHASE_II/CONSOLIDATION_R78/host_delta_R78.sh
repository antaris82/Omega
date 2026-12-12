#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
if [[ $# -ne 1 || "$1" != /* ]]; then echo "Usage: script /absolute/logdir" >&2; exit 2; fi
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "FAIL ${STAGE} rc=${rc}" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=build_R208
lake build R208_R78RepresentedHilbert > "$OUT/build_R208.log" 2>&1
STAGE=one_axiom_process
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R78/R78_OneAudit.lean > "$OUT/one_axioms.log" 2>&1
STAGE=validate
python3 -B PHASE_II/CONSOLIDATION_R78/validate_axioms.py "$OUT/one_axioms.log" > "$OUT/validate.log" 2>&1
STAGE=finish
printf '%s\n' 'R78 DELTA PASS (not full release); one focused build, one axiom process; no new environment export' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
echo 'R78 DELTA PASS'
