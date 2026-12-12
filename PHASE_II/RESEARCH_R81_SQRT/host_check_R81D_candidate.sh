#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'Usage: host_check_R81D_candidate.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'Output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=candidate
trap 'rc=$?; echo "FAIL ${STAGE} rc=${rc}" > "$OUT/FAIL.txt"; exit "$rc"' ERR
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R81_SQRT/CANDIDATES/R81D_RationalSqrtApprox.lean > "$OUT/candidate.log" 2>&1
python3 - "$OUT/candidate.log" <<'PY'
import re,sys
s=open(sys.argv[1]).read()
assert not re.search(r'(^|\n).*error:',s), 'Lean reported error'
rows=re.findall(r"^'([^']+)' depends on axioms: \[([^]]*)\]$",s,re.M)
assert len(rows)==10, (len(rows),rows)
for n,a in rows:
 assert set(x.strip() for x in a.split(',') if x.strip())<={'propext','Quot.sound'},(n,a)
print('PASS 10 new theorem profiles')
PY
printf '%s\n' 'R81D CANDIDATE PASS (not integrated nor full-release)' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
