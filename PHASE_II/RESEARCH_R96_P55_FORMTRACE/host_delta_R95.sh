#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'usage: ... /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Logdir must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "R95 FAIL stage=$STAGE rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
python3 -B PHASE_II/RESEARCH_R96_P55_FORMTRACE/P55_R96_FormShell_Exact.py > "$OUT/form_model.log" 2>&1
STAGE=targeted_build
lake build R217_P55TernaryLift > "$OUT/build.log" 2>&1
STAGE=axiom_process
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R96_P55_FORMTRACE/R95_OneAudit.lean > "$OUT/axioms.log" 2>&1
STAGE=validate
python3 -B PHASE_II/RESEARCH_R96_P55_FORMTRACE/validate_R95.py "$OUT/axioms.log" > "$OUT/validate.log" 2>&1
printf 'R95 INCREMENTAL PASS: R217 built, 32 allowed axiom profiles; P55 still OPEN
' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
