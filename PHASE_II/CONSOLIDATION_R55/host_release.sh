#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
command -v lake >/dev/null || { echo 'FAIL: lean/lake missing'; exit 11; }
LOG="${1:-${TMPDIR:-/tmp}/cnna_r55_release}"
mkdir -p "$LOG"
python3 -B CLEAN_VERIFY.py > "$LOG/clean.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R54/check_integration.py > "$LOG/r54_historical.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R55/check_integrity.py > "$LOG/r55_integrity.log" 2>&1
python3 -B PHASE_II/RESEARCH_R55/check_source_anchors.py > "$LOG/ab01_source_anchors.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$LOG/knowledge.log" 2>&1
lake env lean --version > "$LOG/lean_version.log" 2>&1
lake build R192_R54CoverAndChoice > "$LOG/R192.log" 2>&1
lake env lean -DmaxHeartbeats=1000000 PHASE_II/CONSOLIDATION_R55/R55_24AxiomAudit.lean > "$LOG/axioms.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R55/check_audit.py "$LOG/axioms.log" > "$LOG/audit_check.log" 2>&1
lake build > "$LOG/build.log" 2>&1
lake check > "$LOG/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$LOG/release_audits.log" 2>&1
printf 'PASS R55 release only after all commands returned zero\n' | tee "$LOG/PASS.log"
