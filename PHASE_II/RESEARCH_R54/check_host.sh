#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
command -v lake >/dev/null || { echo 'FAIL: lake unavailable'; exit 1; }
OUT="${1:-${TMPDIR:-/tmp}/cnna_r54_research_logs}"
mkdir -p "$OUT"
python3 -B PHASE_II/RESEARCH_R54/check_prehost.py > "$OUT/prehost.log" 2>&1
for module in R54PinnedCompletionOfChoice R54CliffordGeneratedMonoid R54MarkedCoxeterNontrivial; do
  lake env lean -DmaxHeartbeats=1000000 "PHASE_II/RESEARCH_R54/STAGED/$module.lean" > "$OUT/$module.log" 2>&1 || { cat "$OUT/$module.log"; exit 1; }
  if grep -E '(warning:|error:|sorryAx|Classical.choice)' "$OUT/$module.log"; then echo "FAIL $module"; exit 2; fi
done
python3 -B PHASE_II/RESEARCH_R54/check_new_axioms.py "$OUT" > "$OUT/axiom_assertions.log" 2>&1
printf 'PASS R54 staged Lean individual checks; R54 combined release is separate. Logs: %s\n' "$OUT"
