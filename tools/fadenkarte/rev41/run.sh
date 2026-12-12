#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
if [[ "$#" -ne 2 ]]; then
    echo 'Verwendung: bash tools/fadenkarte/rev41/run.sh /pfad/rohexport /pfad/ausgabe' >&2
    exit 2
fi
EXP="$(cd "$1" && pwd)"
mkdir -p "$2"
OUT="$(cd "$2" && pwd)"
python3 -B "$ROOT/tools/fadenkarte/rev41/review_pipeline.py" \
    "$ROOT" "$OUT" "$ROOT/PHASE_II/FADENKLASSIFIKATION_REV41/CLAUDE_ORIGINAL" \
    "$EXP/graph.tsv" "$EXP/binders.tsv"
python3 -B "$ROOT/tools/fadenkarte/rev41/validate.py" "$ROOT" "$OUT"
