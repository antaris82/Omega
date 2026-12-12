#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
out=CLEAN_HOST_LOGS/PREMISEN_AKTUELL
mkdir -p "$out"
python3 -B tools/premise_index.py --prepare "$out/PremiseIndex.lean"
lake env lean "$out/PremiseIndex.lean" > "$out/premises.tsv" 2>&1 || { tail -60 "$out/premises.tsv"; exit 1; }
python3 -B tools/premise_index.py --export "$out/premises.tsv"
printf 'Aktueller Prämissenexport: %s/premises.tsv\n' "$out"
