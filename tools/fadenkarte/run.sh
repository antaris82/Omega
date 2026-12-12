#!/usr/bin/env bash
# Fadenkarte und Prämissenklassifikation aus dem gebauten Projekt erzeugen.
# Aufruf (aus der Projektwurzel):  bash tools/fadenkarte/run.sh <ausgabeverzeichnis> [konfig.json]
# Voraussetzung: lake build ist gelaufen (.lake vorhanden). Kein Frischbuild, kein lake check.
set -euo pipefail
ROOT="$(pwd)"; OUT="$(mkdir -p "$1" && cd "$1" && pwd)"; CFG="${2:-$ROOT/tools/fadenkarte/FAEDEN_KONFIG.json}"
T="$ROOT/tools/fadenkarte"
python3 "$T/gen_lean.py" "$ROOT" "$OUT"
python3 - "$ROOT/RESEARCH_REGISTRY.json" "$OUT/headnames.txt" <<'PY'
import json,sys
pk=json.load(open(sys.argv[1]))['praemissen_klassen']; s=set()
for k in pk:
    n=k[5:] if k.startswith('data:') else k
    n=n[2:] if n.startswith('∀→') else n
    if n: s.add(n)
open(sys.argv[2],'w').write('\n'.join(sorted(s)))
PY
for f in DepGraph Klass Heads Discharge DeclMeta; do
  echo "== $f"; lake env lean -DmaxHeartbeats=0 "$OUT/$f.lean"
done
python3 "$T/classify.py" "$ROOT/RESEARCH_REGISTRY.json" "$OUT" "$OUT/klassifikation"
python3 "$T/fadenkarte.py" "$OUT" "$ROOT/RESEARCH_REGISTRY.json" "$CFG" "$OUT/fadenkarte"
echo "FADENKARTE/KLASSIFIKATION FERTIG: $OUT"
