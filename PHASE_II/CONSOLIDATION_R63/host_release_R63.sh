#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: bash PHASE_II/CONSOLIDATION_R63/host_release_R63.sh /absolute/output/dir}"
mkdir -p "$OUT"
cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R63/verify_R63.py > "$OUT/verify_r63.log" 2>&1
lake build R195_R62DirectEnergyStar > "$OUT/r195_build.log" 2>&1
for n in EnergyLimitCross ThreeChildrenTriangle; do
  lake env lean -DmaxHeartbeats=0 "Interfaces/LocalGlobalBridge/ConsolidatedR62/$n.lean" > "$OUT/axioms_$n.log" 2>&1
  if grep -Eq 'error\(|error:|sorryAx|Classical.choice' "$OUT/axioms_$n.log"; then
    echo "FAIL: forbidden axiom or elaboration error in $n" >&2; exit 1
  fi
done
python3 - "$OUT" <<'PY'
import pathlib,sys
out=pathlib.Path(sys.argv[1])
queries={
 'EnergyLimitCross':['r62_mixedCross_converges_of_three_energy_limits','r62_directEnergy_cauchySchwarz','r62_mixedCross_limit_unique'],
 'ThreeChildrenTriangle':['r62_threeChildren_of_ge_three','r62_starLeafVertex_ne','r62_starTriangle_realized_of_ge_three','r62_starOffdiag_nonzero']}
for fn,names in queries.items():
 t=(out/f'axioms_{fn}.log').read_text()
 for n in names:
  lines=[line for line in t.splitlines() if "'LocalStar.Rootless."+n+"'" in line]
  if len(lines)!=1:raise SystemExit('FAIL missing/duplicate axiom profile '+n)
  line=lines[0]
  if 'does not depend on any axioms' in line:continue
  if 'depends on axioms: [' not in line:raise SystemExit('FAIL bad axiom profile '+n)
  axs={x.strip() for x in line.split('depends on axioms: [',1)[1].split(']',1)[0].split(',')}
  if not axs <= {'propext','Quot.sound'}:raise SystemExit('FAIL forbidden axioms '+n+': '+str(axs))
print('PASS seven R62 theorem profiles')
PY
lake build > "$OUT/full_build.log" 2>&1
lake check > "$OUT/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$OUT/audits.log" 2>&1
# The follow-up research modules remain outside defaultTargets and are tested separately.
for n in CrossLimitEquivalence HaarEnergyBridge EnergyLimitTail; do
  lake env lean -DmaxHeartbeats=0 "PHASE_II/RESEARCH_R63/CANDIDATES/$n.lean" > "$OUT/candidate_$n.log" 2>&1
  if grep -Eq 'error\(|error:|sorryAx|Classical.choice' "$OUT/candidate_$n.log"; then
    echo "FAIL: R63 candidate $n" >&2; exit 1
  fi
done
python3 - "$OUT" <<'PY'
import pathlib,sys
p=pathlib.Path(sys.argv[1]); q={
 'CrossLimitEquivalence':['r63_sumEnergy_converges_of_crossLimit','r63_sumEnergyLimit_exists_iff_crossLimit_exists'],
 'HaarEnergyBridge':['r63_haarDirectCrossValue_eq_pair','r63_haarProvides_three_energy_limits'],
 'EnergyLimitTail':['r63_energyLimit_implies_tailTight']}
for fn,ns in q.items():
 t=(p/f'candidate_{fn}.log').read_text()
 for n in ns:
  lines=[line for line in t.splitlines() if "'LocalStar.Rootless."+n+"'" in line]
  if len(lines)!=1:raise SystemExit('FAIL missing/duplicate query '+n)
  if 'does not depend on any axioms' in lines[0]:continue
  if 'depends on axioms: [' not in lines[0]:raise SystemExit('FAIL no axiom profile '+n)
  axs=set(x.strip() for x in lines[0].split('depends on axioms: [',1)[1].split(']',1)[0].split(','))
  if not axs <= {'propext','Quot.sound'}:raise SystemExit('FAIL forbidden axioms '+n+': '+str(axs))
print('PASS five R63 followup theorems')
PY
lake env lean -DmaxHeartbeats=0 tools/export/ExportDeps_All.lean > "$OUT/environment.tsv" 2> "$OUT/environment.err"
python3 -B tools/export/check_export.py "$OUT/environment.tsv" > "$OUT/export_check.log" 2>&1
bash tools/fadenkarte/run.sh "$OUT/fadenkarte" > "$OUT/fadenkarte.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py build > "$OUT/knowledge_build.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$OUT/knowledge_validate.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py > "$OUT/rev44.log" 2>&1
printf 'PASS R63 R195 combined and five candidate theorems plus current exporter; editorial NOT_READY remains.\n' | tee "$OUT/PASS.txt"
(cd "$OUT"; sha256sum *.log PASS.txt > SHA256SUMS)
