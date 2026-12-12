#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: bash PHASE_II/CONSOLIDATION_R64/host_release_R64.sh /absolute/log-directory}"
mkdir -p "$OUT"
cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R64/verify_R64.py > "$OUT/verify_R64.log" 2>&1
lake build R196_R63EnergyLimitBridges > "$OUT/r196_build.log" 2>&1
for m in CrossLimitEquivalence HaarEnergyBridge EnergyLimitTail; do
  lake env lean -DmaxHeartbeats=0 "Interfaces/LocalGlobalBridge/ConsolidatedR63/${m}.lean" > "$OUT/axioms_${m}.log" 2>&1
  if grep -Eq 'error\(|error:|sorryAx|Classical.choice' "$OUT/axioms_${m}.log"; then echo "FAIL: $m" >&2; exit 1; fi
done
python3 - "$OUT" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]); groups={
'CrossLimitEquivalence':['r63_sumEnergy_converges_of_crossLimit','r63_sumEnergyLimit_exists_iff_crossLimit_exists'],
'HaarEnergyBridge':['r63_haarDirectCrossValue_eq_pair','r63_haarProvides_three_energy_limits'],
'EnergyLimitTail':['r63_energyLimit_implies_tailTight']}
for module,names in groups.items():
 s=(p/f'axioms_{module}.log').read_text()
 for name in names:
  a=[l for l in s.splitlines() if "'LocalStar.Rootless."+name+"' depends on axioms:" in l or "'LocalStar.Rootless."+name+"' does not depend on any axioms" in l]
  if len(a)!=1:raise SystemExit('missing or duplicate '+name)
  if 'does not depend on any axioms' in a[0]:continue
  ax={x.strip() for x in a[0].split('depends on axioms: [',1)[1].split(']',1)[0].split(',')}
  if ax - {'propext','Quot.sound'}:raise SystemExit('forbidden axioms '+name)
print('PASS 5 transitive R63 theorem profiles (scope only)')
PY2
lake build > "$OUT/full_build.log" 2>&1
lake check > "$OUT/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$OUT/audits.log" 2>&1
for m in EnergyDomainAddClosure HaarRepresentableLimits; do
  lake env lean -DmaxHeartbeats=0 "PHASE_II/RESEARCH_R64/CANDIDATES/${m}.lean" > "$OUT/candidate_${m}.log" 2>&1
  if grep -Eq 'error\(|error:|sorryAx|Classical.choice' "$OUT/candidate_${m}.log"; then echo "FAIL candidate $m" >&2; exit 1; fi
done
python3 - "$OUT" <<'PY2'
from pathlib import Path
import sys
p=Path(sys.argv[1]); groups={
'EnergyDomainAddClosure':['r64_energyLimit_addClosed_iff_crossConvergent'],
'HaarRepresentableLimits':['r64_haarRepresentable_has_energyLimit','r64_haarRepresentable_has_crossLimit','r64_haarRepresentable_sum_has_energyLimit','r64_haarRepresentable_direct_cauchySchwarz']}
for mod,names in groups.items():
 s=(p/f'candidate_{mod}.log').read_text()
 for name in names:
  a=[l for l in s.splitlines() if "'LocalStar.Rootless."+name+"' depends on axioms:" in l or "'LocalStar.Rootless."+name+"' does not depend on any axioms" in l]
  if len(a)!=1:raise SystemExit('missing or duplicate candidate profile '+name)
  if 'does not depend on any axioms' in a[0]:continue
  ax={x.strip() for x in a[0].split('depends on axioms: [',1)[1].split(']',1)[0].split(',')}
  if ax-{'propext','Quot.sound'}:raise SystemExit('forbidden axioms '+name)
print('PASS 5 candidate theorem profiles only after actual Lean execution')
PY2
lake env lean -DmaxHeartbeats=0 tools/export/ExportDeps_All.lean > "$OUT/environment.tsv" 2> "$OUT/environment.err"
python3 -B tools/export/check_export.py "$OUT/environment.tsv" > "$OUT/export_check.log" 2>&1
bash tools/fadenkarte/run.sh "$OUT/fadenkarte" > "$OUT/fadenkarte.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py build > "$OUT/knowledge_build.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$OUT/knowledge_validate.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py > "$OUT/rev44.log" 2>&1
printf 'PASS R64 R196 joint + 5 new candidate proofs + environment 1529 (editorial NOT_READY)\n' > "$OUT/PASS.txt"
(cd "$OUT" && sha256sum *.log environment.tsv fadenkarte/graph.tsv PASS.txt > SHA256SUMS_ALL)
