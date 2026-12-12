#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'usage: $0 /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Logdir must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "R94 FAIL stage=$STAGE rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
cd "$ROOT"
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
python3 -B PHASE_II/RESEARCH_R94_P55_TERNARY_STAGE/P55_R94_FORM_MODEL.py > "$OUT/form_model.log" 2>&1
STAGE=lean_candidate
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R94_P55_TERNARY_STAGE/P55_R94_TernaryTrunc.lean > "$OUT/lean.log" 2>&1
STAGE=check_no_issues
if grep -Eq '(^|[[:space:]])(error:|sorryAx|Classical.choice)' "$OUT/lean.log"; then
  echo 'Forbidden error, sorryAx or Classical.choice detected' >&2; exit 1
fi
printf 'R94 CANDIDATE built with Lean; P55 still OPEN; form tail remains conditional
' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
