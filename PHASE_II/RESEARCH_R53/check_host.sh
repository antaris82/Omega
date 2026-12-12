#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"
command -v lake >/dev/null || { echo 'NOT_RUN: no lake executable'; exit 2; }
DEST="${1:-${TMPDIR:-/tmp}/cnna_r53_host}"
mkdir -p "$DEST"
python3 -B PHASE_II/RESEARCH_R53/check_prehost.py > "$DEST/prehost.log" 2>&1
for STEM in R53CyclicOrderFive R53HaarReflectionIsometry R53PinnedCompletionExactStrength R53SignedShellEmbedding R53FiveEdgeAmbientOperator; do
  SRC="PHASE_II/RESEARCH_R53/STAGED/${STEM}.lean"
  LOG="$DEST/${STEM}.log"
  if ! lake env lean -DmaxHeartbeats=0 "$SRC" > "$LOG" 2>&1; then
    echo "FAIL: $STEM elaboration; see $LOG"; tail -35 "$LOG"; exit 1
  fi
  if grep -E '(^| )error:|(^| )warning:|sorryAx|Classical.choice' "$LOG"; then
    echo "FAIL: $STEM unexpected diagnostic/axiom";exit 1
  fi
  python3 -B PHASE_II/RESEARCH_R53/check_host_axioms.py "$SRC" "$LOG"
done
printf 'PASS R53 isolated five-file Lean host verification (NOT a full project release), logs=%s\n' "$DEST"
