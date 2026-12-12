#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo "Usage: $0 /absolute/outdir" >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Output must be outside repository' >&2;exit 2;; esac
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "P55 R92 FAIL stage=$STAGE rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=exact_model
python3 -B PHASE_II/RESEARCH_R92_P55_EXPLICIT/P55_WordModel_Exact.py --depth 8 > "$OUT/exact_model.log" 2>&1
STAGE=lean
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R92_P55_EXPLICIT/P55_R92_AllCandidates.lean > "$OUT/lean.log" 2>&1
STAGE=ax_validation
python3 -B PHASE_II/RESEARCH_R92_P55_EXPLICIT/validate_R92_axioms.py "$OUT/lean.log" > "$OUT/validate.log" 2>&1
printf 'P55 R92 CANDIDATE PASS (one Lean process, 6 new theorems; P55 STILL OPEN)\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
