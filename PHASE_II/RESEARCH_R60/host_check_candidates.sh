#!/usr/bin/env bash
# Intended for the host with the R58/R59 built .olean tree; never promotes these files.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: bash PHASE_II/RESEARCH_R60/host_check_candidates.sh /absolute/log/output-directory}"
mkdir -p "$OUT"
cd "$ROOT"
lean --version > "$OUT/lean_version.txt"
for C in TailTightScale HaarCauchySchwarzTransfer StarTriangle; do
  echo "Checking candidate $C" >&2
  lake env lean -DmaxHeartbeats=0 "PHASE_II/RESEARCH_R60/CANDIDATES/$C.lean" > "$OUT/${C}.log" 2>&1
  if grep -E 'error:|sorryAx|Classical.choice' "$OUT/${C}.log"; then
    echo "Fail-closed: forbidden axiom/error in $C" >&2
    exit 1
  fi
done
echo 'PASS three isolated Lean candidate checks (subject to saved logs)' | tee "$OUT/PASS.txt"
