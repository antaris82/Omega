#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
if [[ $# -ne 1 || "$1" != /* ]]; then echo 'Usage: script /absolute/output-dir' >&2; exit 2; fi
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "FAIL $STAGE rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=build_R207
lake build R207_R76ProjectiveImage > "$OUT/build_R207.log" 2>&1
STAGE=one_axiom_process
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R77_PROJECTIVE_IMAGE/CANDIDATES/R77D_ModulusImpliesBounded.lean > "$OUT/one_axioms.log" 2>&1
STAGE=validate
python3 -B PHASE_II/RESEARCH_R77_PROJECTIVE_IMAGE/validate_axioms.py "$OUT/one_axioms.log" > "$OUT/validate.log" 2>&1
STAGE=finish
printf 'R76 delta R207 target built; R77 candidate checked with one axiom process. No full release.\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
echo 'R76 DELTA PASS'
