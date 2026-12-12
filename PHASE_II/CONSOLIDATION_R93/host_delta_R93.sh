#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'usage: $0 /absolute/output_dir' >&2;exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Log dir must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "R93 FAIL stage=$STAGE rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=targeted_build
lake build R216_P55StageScale > "$OUT/build.log" 2>&1
STAGE=one_axiom_process
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R93/R93_OneAudit.lean > "$OUT/axioms.log" 2>&1
STAGE=validate
python3 -B PHASE_II/CONSOLIDATION_R93/validate_R93.py "$OUT/axioms.log" > "$OUT/validate.log" 2>&1
printf 'R93 INCREMENTAL PASS: targeted R216 build; exactly one Lean axiom process; 10 declarations; P55 still open\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
