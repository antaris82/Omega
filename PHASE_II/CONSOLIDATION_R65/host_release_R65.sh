#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: bash PHASE_II/CONSOLIDATION_R65/host_release_R65.sh /absolute/log-directory}"
mkdir -p "$OUT"
cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R65/verify_R65.py > "$OUT/verify_R65.log" 2>&1
lake build R197_R64TailEnergyDomain > "$OUT/r197_build.log" 2>&1
for n in EnergyDomainAddClosure HaarRepresentableLimits; do
  lake env lean -DmaxHeartbeats=0 "Interfaces/LocalGlobalBridge/ConsolidatedR64/${n}.lean" > "$OUT/axioms_${n}.log" 2>&1
done
lake build > "$OUT/full_build.log" 2>&1
lake check > "$OUT/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$OUT/audits.log" 2>&1
for n in ChoiceTailEnergy ChoiceDirectCauchySchwarz ChoicePinnedHaarEquivalence; do
  lake env lean -DmaxHeartbeats=0 "PHASE_II/RESEARCH_R65/CANDIDATES/${n}.lean" > "$OUT/candidate_${n}.log" 2>&1
done
python3 - "$OUT" <<'PY2'
from pathlib import Path
import re,sys
p=Path(sys.argv[1]); groups={
'axioms_EnergyDomainAddClosure.log':['r64_energyLimit_addClosed_iff_crossConvergent'],
'axioms_HaarRepresentableLimits.log':['r64_haarRepresentable_has_energyLimit','r64_haarRepresentable_has_crossLimit','r64_haarRepresentable_sum_has_energyLimit','r64_haarRepresentable_direct_cauchySchwarz'],
'candidate_ChoiceTailEnergy.log':['r65_tailTight_energyLimit_of_choice','r65_energyLimit_iff_tailTight_of_choice','r65_energyLimit_addClosed_of_choice','r65_energyLimit_crossConvergent_of_choice'],
'candidate_ChoiceDirectCauchySchwarz.log':['r65_tailTight_direct_cauchySchwarz_of_choice'],
'candidate_ChoicePinnedHaarEquivalence.log':['r65_pinned_haarRep_iff_hasEnergyLimit_of_choice']}
for filename,names in groups.items():
 s=(p/filename).read_text()
 if re.search(r'error\(|error:|sorryAx|Classical.choice',s):raise SystemExit('FAIL '+filename)
 for name in names:
  a=[l for l in s.splitlines() if "'LocalStar.Rootless."+name+"' depends on axioms:" in l or "'LocalStar.Rootless."+name+"' does not depend on any axioms" in l]
  if len(a)!=1:raise SystemExit('FAIL profile missing/duplicate '+name)
  if 'does not depend on any axioms' in a[0]:continue
  match=re.search(r'depends on axioms: \[([^]]*)\]',a[0]); assert match,name
  if set(x.strip() for x in match.group(1).split(','))-{'propext','Quot.sound'}:raise SystemExit('FAIL forbidden axiom '+name)
print('PASS: 5 R64 + 6 R65 named axiom scopes')
PY2
lake env lean -DmaxHeartbeats=0 tools/export/ExportDeps_All.lean > "$OUT/environment.tsv" 2> "$OUT/environment.err"
python3 -B tools/export/check_export.py "$OUT/environment.tsv" > "$OUT/export_check.log" 2>&1
bash tools/fadenkarte/run.sh "$OUT/fadenkarte" > "$OUT/fadenkarte.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py build > "$OUT/knowledge_build.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$OUT/knowledge_validate.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py > "$OUT/rev44.log" 2>&1
printf '%s\n' 'PASS R65 R197 combined + 6 candidate proof profiles; editorial NOT_READY' > "$OUT/PASS.txt"
(cd "$OUT" && sha256sum *.log environment.tsv fadenkarte/graph.tsv PASS.txt > SHA256SUMS_ALL)
