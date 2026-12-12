#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
command -v lake >/dev/null || { echo 'FAIL: no lake'; exit 10; }
LOG="${1:-${TMPDIR:-/tmp}/cnna_r55_staged}"
mkdir -p "$LOG"
for stem in R55PB01DepthNoDigits R55PB04CylinderEntourages R55PB11DistanceToResponse; do
  src="PHASE_II/RESEARCH_R55/STAGED/$stem.lean"
  lake env lean -DmaxHeartbeats=1000000 "$src" > "$LOG/$stem.log" 2>&1 || { cat "$LOG/$stem.log";exit 1; }
  if grep -E 'error:|warning:|sorryAx|Classical.choice' "$LOG/$stem.log"; then echo "FAIL $stem"; exit 2; fi
done
printf '%s\n' 'PASS all 3 R55 staged candidates (check exact signatures and axioms in logs)'
