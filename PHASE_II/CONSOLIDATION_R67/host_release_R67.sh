#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: bash PHASE_II/CONSOLIDATION_R67/host_release_R67.sh /absolute/log-directory}"
mkdir -p "$OUT"; cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R67/verify_R67.py > "$OUT/verify_R67.log" 2>&1
lake build R200_R66TruncationLinear R201_R67CompletenessSandwich > "$OUT/r200_r201_build.log" 2>&1
lake env lean -DmaxHeartbeats=0 Interfaces/LocalGlobalBridge/ConsolidatedR66/TruncationCarrierLinearClosure.lean > "$OUT/axioms_R66D.log" 2>&1
lake env lean -DmaxHeartbeats=0 Interfaces/LocalGlobalBridge/ConsolidatedR67/HaarCompletenessSandwich.lean > "$OUT/axioms_R67C.log" 2>&1
cat > "$OUT/axiom_probe_R67C.lean" <<'LEANAUDIT'
import ConsolidatedR67.HaarCompletenessSandwich
#print axioms LocalStar.Rootless.r67C_c1
#print axioms LocalStar.Rootless.r67C_c2
#print axioms LocalStar.Rootless.r67C_c3
#print axioms LocalStar.Rootless.r67C_c4
#print axioms LocalStar.Rootless.r67C_c5
#print axioms LocalStar.Rootless.r67C_c6
#print axioms LocalStar.Rootless.r67C_c7
#print axioms LocalStar.Rootless.r67C_id1
#print axioms LocalStar.Rootless.r67C_id2
#print axioms LocalStar.Rootless.r67C_id3
#print axioms LocalStar.Rootless.r67C_id4
#print axioms LocalStar.Rootless.r67C_id5
#print axioms LocalStar.Rootless.r67C_id6
#print axioms LocalStar.Rootless.r67C_id7
#print axioms LocalStar.Rootless.r67C_sq_le_of_abs_le
#print axioms LocalStar.Rootless.r67C_le_of_sq_le
#print axioms LocalStar.Rootless.r67C_abs_le_of_sq_le
#print axioms LocalStar.Rootless.r67C_nodup_single
#print axioms LocalStar.Rootless.r67C_g_energy_le
#print axioms LocalStar.Rootless.r67C_g_squareBound
#print axioms LocalStar.Rootless.r67C_U0_drop
#print axioms LocalStar.Rootless.r67C_U0_energy_le
#print axioms LocalStar.Rootless.r67C_U0_haarRep
#print axioms LocalStar.Rootless.r67C_haarClassComplete_of_choice
#print axioms LocalStar.Rootless.r67C_unrestrictedCompleteness_of_haarClassComplete
#print axioms LocalStar.Rootless.r67C_haarClassComplete_sandwich
LEANAUDIT
lake env lean -DmaxHeartbeats=0 "$OUT/axiom_probe_R67C.lean" > "$OUT/axioms_R67C_all.log" 2>&1
lake build > "$OUT/full_build.log" 2>&1
lake check > "$OUT/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$OUT/audits.log" 2>&1
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R67/CANDIDATES/PinnedLimitRepresentationCriterion.lean > "$OUT/candidate_R67D.log" 2>&1
python3 - "$OUT" <<'PYCHK'
import sys,re
from pathlib import Path
p=Path(sys.argv[1]); groups={
'axioms_R66D.log':['r66D_truncationData_zero','r66D_truncationData_add','r66D_truncationData_neg','r66D_truncationData_scale'],
'axioms_R67C.log':['r67C_sq_le_of_abs_le','r67C_abs_le_of_sq_le','r67C_U0_haarRep','r67C_haarClassComplete_of_choice','r67C_unrestrictedCompleteness_of_haarClassComplete','r67C_haarClassComplete_sandwich'],
'candidate_R67D.log':['r67D_limitWithTruncation_yields_classLimit','r67D_haarClassComplete_iff_pinnedLimitWithTruncation'],
'axioms_R67C_all.log':['r67C_c1', 'r67C_c2', 'r67C_c3', 'r67C_c4', 'r67C_c5', 'r67C_c6', 'r67C_c7', 'r67C_id1', 'r67C_id2', 'r67C_id3', 'r67C_id4', 'r67C_id5', 'r67C_id6', 'r67C_id7', 'r67C_sq_le_of_abs_le', 'r67C_le_of_sq_le', 'r67C_abs_le_of_sq_le', 'r67C_nodup_single', 'r67C_g_energy_le', 'r67C_g_squareBound', 'r67C_U0_drop', 'r67C_U0_energy_le', 'r67C_U0_haarRep', 'r67C_haarClassComplete_of_choice', 'r67C_unrestrictedCompleteness_of_haarClassComplete', 'r67C_haarClassComplete_sandwich']}
for filename,names in groups.items():
 s=(p/filename).read_text()
 if re.search(r'error:|sorryAx|Classical.choice',s):raise SystemExit('FAIL '+filename)
 for name in names:
  rows=[ln for ln in s.splitlines() if "'LocalStar.Rootless."+name+"' depends on axioms:" in ln or "'LocalStar.Rootless."+name+"' does not depend on any axioms" in ln]
  if len(rows)!=1:raise SystemExit('FAIL profile '+name)
  if 'does not depend on any axioms' in rows[0]:continue
  match=re.search(r'depends on axioms: \[([^]]*)\]',rows[0]);assert match,name
  if set(x.strip() for x in match.group(1).split(','))-{'propext','Quot.sound'}:raise SystemExit('FAIL forbidden axiom '+name)
print('PASS 4 R66D + 26 R67C public theorems + 2 R67D axiom profiles')
PYCHK
lake env lean -DmaxHeartbeats=0 tools/export/ExportDeps_All.lean > "$OUT/environment.tsv" 2> "$OUT/environment.err"
python3 -B tools/export/check_export.py "$OUT/environment.tsv" > "$OUT/export_check.log" 2>&1
bash tools/fadenkarte/run.sh "$OUT/fadenkarte" > "$OUT/fadenkarte.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py build > "$OUT/knowledge_build.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$OUT/knowledge_validate.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py > "$OUT/rev44.log" 2>&1
printf 'PASS R67 R200/R201 joint integration + R67D candidate, editorial NOT_READY\n' > "$OUT/PASS.txt"
(cd "$OUT" && sha256sum *.log environment.tsv fadenkarte/graph.tsv PASS.txt > SHA256SUMS_ALL)
