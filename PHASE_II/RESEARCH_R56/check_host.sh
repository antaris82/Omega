#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"
command -v lake >/dev/null || { echo 'FAIL: lake fehlt, no kernel run'; exit 1; }
OUT="${1:-${TMPDIR:-/tmp}/cnna_r56_host}"
mkdir -p "$OUT"
python3 -B PHASE_II/RESEARCH_R56/check_prehost.py > "$OUT/prehost.log" 2>&1
for stem in R56HaarStrongClosedOfChoice R56FiniteDtNPolarizationBridge; do
  lake env lean -DmaxHeartbeats=0 "PHASE_II/RESEARCH_R56/STAGED/${stem}.lean" > "$OUT/${stem}.log" 2>&1 || { cat "$OUT/${stem}.log"; echo "FAIL: $stem"; exit 1; }
done
python3 -B PHASE_II/RESEARCH_R56/audit_axiom_logs.py "$OUT" | tee "$OUT/axiom_summary.log"
echo 'PASS R56 STAGED SOURCE TESTS ONLY; NOT a joint Lake build or new release'
