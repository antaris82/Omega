#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
command -v lake >/dev/null || { echo 'FAIL: no lake'; exit 1; }
LOG="${1:-${TMPDIR:-/tmp}/cnna_r54_release_logs}"
mkdir -p "$LOG"
python3 -B CLEAN_VERIFY.py > "$LOG/clean.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R54/check_integration.py > "$LOG/integration.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$LOG/knowledge.log" 2>&1
lake env lean --version > "$LOG/lean_version.log" 2>&1
lake build R191_R53Closure > "$LOG/R191_R53Closure.log" 2>&1
lake env lean -DmaxHeartbeats=1000000 PHASE_II/CONSOLIDATION_R54/R53_CombinedAxiomAudit.lean > "$LOG/R53_axioms.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R54/check_axioms.py "$LOG/R53_axioms.log" > "$LOG/R53_axioms_assert.log" 2>&1
lake build > "$LOG/full_build.log" 2>&1
lake check > "$LOG/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$LOG/release_audits.log" 2>&1
printf 'PASS R54 combined host check and release audits (not generated without actual success)\n' | tee "$LOG/PASS.log"
