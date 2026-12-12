#!/usr/bin/env bash
# Classify only: no Lean, no fadenkarte, no Astra. Requires real graph + binder export.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
EXPORT="$(cd "$1" && pwd)"
OUT="$(mkdir -p "$2" && cd "$2" && pwd)"
T="$ROOT/tools/fadenkarte/rev40"
for F in graph.tsv binders.tsv; do test -f "$EXPORT/$F" || { echo "MISSING $EXPORT/$F"; exit 1; }; done
python3 "$T/generate_classification.py" "$ROOT" "$T/FADEN_TAXONOMIE_SEED.json" \
  "$EXPORT/graph.tsv" "$EXPORT/binders.tsv" "$OUT" \
  "$ROOT/PHASE_II/FADENKLASSIFIKATION_REV40/GRAPHCLUSTER_R3.tsv"
python3 "$T/render_classification_docs.py" "$ROOT" "$OUT" "$ROOT/PHASE_II/FADENKLASSIFIKATION_REV40/KOPFKLASSIFIKATION_REV39_HOST.tsv"
python3 "$T/prepare_complex_configs.py" "$OUT"
python3 "$T/validate_taxonomy.py" "$ROOT" "$OUT"
echo 'REV40 TAXONOMIE PASS (nur Quellen- und Datenprüfung; ASTRA NICHT FREIGEGEBEN)'
