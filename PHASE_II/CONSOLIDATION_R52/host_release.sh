#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"
command -v lake >/dev/null || { echo 'FAIL: lake not installed'; exit 1; }
DEST="${1:-${TMPDIR:-/tmp}/cnna_r52_host}"
mkdir -p "$DEST"
python3 -B CLEAN_VERIFY.py > "$DEST/clean_verify.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R52/check_r52.py > "$DEST/integration_integrity.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$DEST/knowledge_validate.log" 2>&1
lake build R190_R51Closure > "$DEST/r51_module_build.log" 2>&1
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R52/R51AxiomAudit.lean > "$DEST/r51_axioms.log" 2>&1
if grep -E '(error:|warning:|sorryAx|Classical.choice)' "$DEST/r51_axioms.log"; then echo 'FAIL: R51 audit'; exit 1; fi
python3 -B PHASE_II/CONSOLIDATION_R52/check_axioms.py "$DEST/r51_axioms.log" > "$DEST/r51_axiom_verification.log" 2>&1
lake build > "$DEST/lake_build.log" 2>&1
lake check > "$DEST/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$DEST/release_audits.log" 2>&1
printf 'PASS R52 host build/check/audit; see %s\n' "$DEST"
