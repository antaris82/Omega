#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: bash PHASE_II/RESEARCH_R62/host_check_R62_candidates.sh /absolute/output/dir}"
mkdir -p "$OUT"
cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify.log" 2>&1
lake build R194_R61ConstructiveEnergy > "$OUT/r194_base_build.log" 2>&1
for n in EnergyLimitCross ThreeChildrenTriangle; do
    lake env lean -DmaxHeartbeats=0 "PHASE_II/RESEARCH_R62/CANDIDATES/$n.lean" > "$OUT/axioms_$n.log" 2>&1
    if grep -Eq 'error\(|error:|sorryAx|Classical.choice' "$OUT/axioms_$n.log"; then
      echo "FAIL forbidden axiom / elaboration error: $n" >&2; exit 1
    fi
done
python3 - "$OUT" <<'PY'
import re,sys,pathlib
out=pathlib.Path(sys.argv[1])
q={
 'EnergyLimitCross':['r62_mixedCross_converges_of_three_energy_limits','r62_directEnergy_cauchySchwarz','r62_mixedCross_limit_unique'],
 'ThreeChildrenTriangle':['r62_threeChildren_of_ge_three','r62_starLeafVertex_ne','r62_starTriangle_realized_of_ge_three','r62_starOffdiag_nonzero']
}
for fn, names in q.items():
 t=(out/f'axioms_{fn}.log').read_text()
 for name in names:
  lines=[line for line in t.splitlines() if f"'LocalStar.Rootless.{name}'" in line and ('depends on axioms' in line or 'does not depend on any axioms' in line)]
  if len(lines)!=1: raise SystemExit(f'FAIL missing/duplicate axiom profile for {name}')
  if 'depends on axioms:' in lines[0]:
   found=set(x.strip() for x in lines[0].split('depends on axioms: [',1)[1].split(']',1)[0].split(','))
   if not found <= {'propext','Quot.sound'}:raise SystemExit(f'FAIL forbidden axiom {name}: {found}')
print('PASS seven axiom profiles: each none or subset [propext, Quot.sound]')
PY
printf 'R62 two candidate files kernel-checked individually; R61 remains last combined green; candidates not integrated into Lake.\n' > "$OUT/PASS.txt"
cd "$OUT"; sha256sum *.log PASS.txt > SHA256SUMS
