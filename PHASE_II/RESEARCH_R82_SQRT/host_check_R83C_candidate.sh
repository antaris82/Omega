#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'Usage: host_check_R83C_candidate.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"; case "$OUT/" in "$ROOT/"*) echo 'Output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=candidate; trap 'rc=$?; echo "FAIL ${STAGE} rc=${rc}" > "$OUT/FAIL.txt"; exit "$rc"' ERR
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R82_SQRT/CANDIDATES/R83C_SqrtUnitAndUniqueness.lean > "$OUT/candidate.log" 2>&1
STAGE=validate
python3 - "$OUT/candidate.log" <<'PYCHK'
import re,sys
s=open(sys.argv[1]).read()
assert not re.search(r'(^|\n).*error:',s),'Lean reported error'
rows=re.findall(r"^'([^']+)' depends on axioms: \[([^]]*)\]$",s,re.M)
expected=[f'LocalStar.Rootless.{x}' for x in ['r83C_clamp01_fixed','r83C_sqrt01_square_on_unit','r83C_nonneg_square_root_unique','r83C_sqrt01_characterization']]
assert [n for n,a in rows]==expected,(rows,expected)
for n,a in rows:assert {w.strip() for w in a.split(',') if w.strip()}<={'propext','Quot.sound'},(n,a)
print('PASS 4 R83C candidate theorems')
PYCHK
printf '%s\n' 'R83C CANDIDATE PASS (separate from R82 integration)' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
