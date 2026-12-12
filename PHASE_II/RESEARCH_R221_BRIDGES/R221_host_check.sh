#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'usage: host_check.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'logs must remain outside source project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "R221 FAIL stage=$STAGE rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=one_lean_process
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R221_BRIDGES/R221_Bruecken_Lean_Kandidaten.lean > "$OUT/lean.log" 2>&1
STAGE=axiom_validator
python3 -B PHASE_II/RESEARCH_R221_BRIDGES/R221_validate_axioms.py "$OUT/lean.log" > "$OUT/validate.log" 2>&1
printf 'R221 CANDIDATE PASS: nine declarations with allowed transitive axioms; no carrier identification implied.\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -maxdepth 1 -type f ! -name SHA256SUMS -printf '%f\0' | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
