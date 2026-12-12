#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
if [[ $# -ne 1 || "$1" != /* ]]; then echo "Usage: $0 /absolute/output-dir" >&2; exit 2; fi
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "FAIL $STAGE rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=build_R205
lake build R205_R73HilbertBridges > "$OUT/build_R205.log" 2>&1
STAGE=one_new_axiom_run
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R74_HILBERT/CANDIDATES/R74_StageTraceFibers.lean > "$OUT/new_axioms.log" 2>&1
STAGE=validate_profiles
python3 -B PHASE_II/RESEARCH_R74_HILBERT/validate_axioms.py "$OUT/new_axioms.log" > "$OUT/axiom_validator.log" 2>&1
STAGE=finish
printf 'R74 DELTA PASS; exactly one targeted library build and one axiom process; NO FULL RELEASE
' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
echo 'R74 DELTA PASS'
