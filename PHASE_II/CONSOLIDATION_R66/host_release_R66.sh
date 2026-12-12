#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: bash PHASE_II/CONSOLIDATION_R66/host_release_R66.sh /absolute/log-directory}"
mkdir -p "$OUT"
cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R66/verify_R66.py > "$OUT/verify_R66.log" 2>&1
lake build R198_R65ChoiceTailEnergy R199_R66TruncationEnergy > "$OUT/r198_r199_build.log" 2>&1
for n in ChoiceTailEnergy ChoiceDirectCauchySchwarz ChoicePinnedHaarEquivalence; do
  lake env lean -DmaxHeartbeats=0 "Interfaces/LocalGlobalBridge/ConsolidatedR65/${n}.lean" > "$OUT/axioms_R65_${n}.log" 2>&1
done
lake env lean -DmaxHeartbeats=0 Interfaces/LocalGlobalBridge/ConsolidatedR66/TruncationDataEnergy.lean > "$OUT/axioms_R66C.log" 2>&1
lake build > "$OUT/full_build.log" 2>&1
lake check > "$OUT/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$OUT/audits.log" 2>&1
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R66/CANDIDATES/TruncationCarrierLinearClosure.lean > "$OUT/candidate_R66D.log" 2>&1
python3 - "$OUT" <<'PY2'
from pathlib import Path
import re,sys
p=Path(sys.argv[1]); groups={
 'axioms_R65_ChoiceTailEnergy.log':['r65_tailTight_energyLimit_of_choice','r65_energyLimit_iff_tailTight_of_choice','r65_energyLimit_addClosed_of_choice','r65_energyLimit_crossConvergent_of_choice'],
 'axioms_R65_ChoiceDirectCauchySchwarz.log':['r65_tailTight_direct_cauchySchwarz_of_choice'],
 'axioms_R65_ChoicePinnedHaarEquivalence.log':['r65_pinned_haarRep_iff_hasEnergyLimit_of_choice'],
 'axioms_R66C.log':['r66C_truncationData_iff_haarRep','r66C_truncationData_energyLimit','r66C_truncationData_crossLimit','r66C_truncationData_sum_energyLimit','r66C_truncationData_direct_cauchySchwarz'],
 'candidate_R66D.log':['r66D_truncationData_zero','r66D_truncationData_add','r66D_truncationData_neg','r66D_truncationData_scale']}
for fname,names in groups.items():
 s=(p/fname).read_text()
 if re.search(r'error\(|error:|sorryAx|Classical.choice',s): raise SystemExit('FAIL '+fname)
 for name in names:
  rows=[t for t in s.splitlines() if "'LocalStar.Rootless."+name+"' depends on axioms:" in t or "'LocalStar.Rootless."+name+"' does not depend on any axioms" in t]
  if len(rows)!=1:raise SystemExit('FAIL axiom profile '+name)
  if 'does not depend on any axioms' in rows[0]: continue
  match=re.search(r'depends on axioms: \[([^]]*)\]',rows[0]); assert match,name
  if set(x.strip() for x in match.group(1).split(','))-{'propext','Quot.sound'}:raise SystemExit('FAIL forbidden axiom '+name)
print('PASS 6 R65 + 5 R66C + 4 R66D axiom profiles')
PY2
lake env lean -DmaxHeartbeats=0 tools/export/ExportDeps_All.lean > "$OUT/environment.tsv" 2> "$OUT/environment.err"
python3 -B tools/export/check_export.py "$OUT/environment.tsv" > "$OUT/export_check.log" 2>&1
bash tools/fadenkarte/run.sh "$OUT/fadenkarte" > "$OUT/fadenkarte.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py build > "$OUT/knowledge_build.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$OUT/knowledge_validate.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py > "$OUT/rev44.log" 2>&1
printf 'PASS R66 R198/R199 integration + R66D candidate, editorial NOT_READY\n' > "$OUT/PASS.txt"
(cd "$OUT" && sha256sum *.log environment.tsv fadenkarte/graph.tsv PASS.txt > SHA256SUMS_ALL)
