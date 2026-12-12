#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
ROOT="$PWD"; TOOLS="$ROOT/tools/host/serial_exports"
OUT=$(realpath -m "${1:?fresh external output directory required}")
GRAPH=$(realpath "${2:-CURRENT_RELEASE_EVIDENCE/graph.tsv}")
BATCHES=${3:-16}
case "$OUT/" in "$ROOT/"*) echo 'Output must be outside source tree' >&2; exit 2;; esac
[[ ! -e "$OUT" ]]
mkdir -p "$OUT"
export LEAN_NUM_THREADS=1
python3 -B "$TOOLS/prepare_export_shards.py" "$ROOT" "$GRAPH" "$OUT/shards" "$BATCHES"
: > "$OUT/shards/TIMINGS.tsv"
for mode in Premise Axiom; do
  for src in "$OUT/shards/$mode"[0-9][0-9].lean; do
    prefix=${src%.lean}; label=$(basename "$prefix")
    python3 -B "$TOOLS/prepare_streaming_export.py" "$src" "$prefix-run.lean" "$prefix.log"
    printf '=== %s %s ===\n' "$(date -Is)" "$label"
    rc=0
    /usr/bin/time -v -o "$prefix.resources" lake env lean "$prefix-run.lean" > "$prefix.diagnostics" 2>&1 || rc=$?
    if ((rc==0)) && grep -Ei '(^error[:(]|^warning:|declaration uses.*sorry|sorryAx)' "$prefix.diagnostics"; then rc=1; fi
    printf '%s\n' "$rc" > "$prefix.exit"
    printf '%s\t%s\t%s\n' "$(date -Is)" "$label" "$rc" >> "$OUT/shards/TIMINGS.tsv"
    ((rc==0)) || exit "$rc"
    tail -n 1 "$prefix.log"
  done
  python3 -B "$TOOLS/merge_export_shards.py" "$ROOT" "$OUT/shards" "$OUT/$mode-merged.log" "$mode"
done
python3 -B "$TOOLS/normalize_environment.py" "$OUT/Axiom-merged.log" "$OUT/environment.tsv"
python3 -B tools/export/check_export.py "$OUT/environment.tsv"
python3 -B tools/host/release_scope.py environment "$OUT/environment.tsv"
cp "$OUT/Premise-merged.log" "$OUT/premises.tsv"
echo 'PASS SERIAL EXPORTS; registry merge remains a separate reviewed step'
