#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
command -v lake >/dev/null || { echo 'FAIL: Lean/lake unavailable; no host PASS'; exit 11; }
LOG="${1:-${TMPDIR:-/tmp}/cnna_r58_release}"
mkdir -p "$LOG"
python3 -B CLEAN_VERIFY.py > "$LOG/clean.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R58/check_integration.py > "$LOG/integration.log" 2>&1
python3 -B PHASE_II/RESEARCH_R56/check_prehost.py > "$LOG/r56_status.log" 2>&1
python3 -B PHASE_II/RESEARCH_R57/check_prehost.py > "$LOG/r57_status.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$LOG/knowledge.log" 2>&1
lake env lean --version > "$LOG/lean_version.log" 2>&1
lake build R193_R56R57Closure > "$LOG/r193_build.log" 2>&1
lake env lean -DmaxHeartbeats=1000000 PHASE_II/CONSOLIDATION_R58/R58_FullAxiomAudit.lean > "$LOG/axiom_queries.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R58/check_axioms.py "$LOG/axiom_queries.log" > "$LOG/axiom_assertions.log" 2>&1
lake build > "$LOG/full_build.log" 2>&1
lake check > "$LOG/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$LOG/audits.log" 2>&1
printf 'PASS R58 full host release; only if all commands ran and returned 0\n' | tee "$LOG/PASS.log"
