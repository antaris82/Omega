#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"
command -v lake >/dev/null || { echo 'FAIL: no lake/Lean 4.35.0 in environment'; exit 11; }
OUT="${1:-${TMPDIR:-/tmp}/cnna_r57_host}"; mkdir -p "$OUT"
python3 -B PHASE_II/RESEARCH_R57/check_prehost.py > "$OUT/prehost.log" 2>&1
lake env lean -DmaxHeartbeats=1000000 PHASE_II/RESEARCH_R57/STAGED/R57StarChartCorrection.lean > "$OUT/R57StarChartCorrection.log" 2>&1 || { cat "$OUT/R57StarChartCorrection.log";exit 2; }
python3 -B PHASE_II/RESEARCH_R57/audit_axioms.py "$OUT/R57StarChartCorrection.log" | tee "$OUT/audit.log"
echo 'PASS R57 standalone kernel candidate; R56 externally pending, R55 remains release baseline'
