#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
command -v lake >/dev/null || { echo 'FAIL: lake fehlt'; exit 10; }
OUT="${CNNA_R50_HOST_OUT:-$HOME/cnna_r50_host_logs}"
mkdir -p "$OUT"
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify.log" 2>&1
lake env lean --version > "$OUT/lean_version.log" 2>&1
lake build R189_ConsolidatedResearch > "$OUT/01_consolidated_lib.log" 2>&1
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R50/ConsolidatedAxiomAudit.lean > "$OUT/02_axioms.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R50/check_axiom_output.py "$OUT/02_axioms.log" > "$OUT/02_axioms_assert.log" 2>&1
lake build > "$OUT/03_full_build.log" 2>&1
lake check > "$OUT/04_lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$OUT/05_release_audits.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$OUT/06_knowledge.log" 2>&1
python3 -B CLEAN_VERIFY.py > "$OUT/07_clean_verify.log" 2>&1
printf '%s\n' 'PASS R50-Hostintegration: alle Befehle ohne Exit-Fehler' | tee "$OUT/08_summary.log"
