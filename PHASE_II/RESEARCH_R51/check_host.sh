#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"
command -v lake >/dev/null || { echo 'FAIL: lake not installed'; exit 1; }
DEST="${1:-${TMPDIR:-/tmp}/cnna_r51_check}"
mkdir -p "$DEST"
python3 -B PHASE_II/RESEARCH_R51/check_prehost.py
for stem in CyclicCliffordActionFiber ConstructiveHalfPhase SignedFiveCycle PinnedCompletenessNecessary; do
  echo "TESTING R51 staged $stem"
  lake env lean -DmaxHeartbeats=0 "PHASE_II/RESEARCH_R51/STAGED/$stem.lean" > "$DEST/$stem.log" 2>&1 || { cat "$DEST/$stem.log"; exit 1; }
  if grep -E '(error:|warning:|sorryAx|Classical.choice)' "$DEST/$stem.log"; then
    echo "FAIL: $stem has error/warning/disallowed axiom"; exit 1
  fi
done
printf 'PASS R51 staged kernel checks, inspect all axioms in %s\n' "$DEST"
