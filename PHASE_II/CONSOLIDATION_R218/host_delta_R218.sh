#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'usage: ... /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'logdir must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "R218 FAIL stage=$STAGE rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=targeted_build
lake build R218_P55Closed > "$OUT/build.log" 2>&1
STAGE=axiom_process
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R218/R218_OneAudit.lean > "$OUT/axioms.log" 2>&1
STAGE=validate
python3 -B PHASE_II/CONSOLIDATION_R218/validate_R218.py "$OUT/axioms.log" > "$OUT/validate.log" 2>&1
printf 'R218 TARGETED HOST PASS: R218_P55Closed; 41 allowed axiom profiles; P55 closed on G575 concrete nonzero mode. No full release claimed.\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
