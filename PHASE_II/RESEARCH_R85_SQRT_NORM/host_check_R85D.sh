#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'Usage: host_check_R85D.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"; case "$OUT/" in "$ROOT/"*) echo 'Output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=candidate; trap 'rc=$?; echo "FAIL ${STAGE} rc=${rc}" > "$OUT/FAIL.txt"; exit "$rc"' ERR
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R85_SQRT_NORM/CANDIDATES/R85D_SqrtLawsHaarNorm.lean > "$OUT/candidate.log" 2>&1
STAGE=validate
python3 - "$OUT/candidate.log" <<'PYCHK'
import re,sys
s=open(sys.argv[1]).read()
assert not re.search(r'(^|\n).*error:',s),'Lean reported error'
rows=re.findall(r"^'([^']+)' depends on axioms: \[([^]]*)\]$",s,re.M)
want=[f'LocalStar.Rootless.{x}' for x in [
  'r85D_sqrt_mono','r85D_sqrt_mul','r85D_absR_square','r85D_sqrt_square_absR',
  'r85D_energyNorm_nonneg','r85D_energyNorm_square','r85D_energyNorm_zero_iff',
  'r85D_energyNorm_scale','r85D_addSquare','r85D_pair_le_norm_mul','r85D_energyNorm_triangle']]
assert [n for n,a in rows]==want,(rows,want)
for n,ax in rows:
  assert {x.strip() for x in ax.split(',') if x.strip()} <= {'propext','Quot.sound'},(n,ax)
print('PASS exactly 11 R85 candidate axiom profiles')
PYCHK
printf '%s\n' 'R85D CANDIDATE PASS (separate from R84 integration)' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
