#!/usr/bin/env bash
# Host only, requires existing .olean data; writes exclusively outside project.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
OUT="$(mkdir -p "$1" && cd "$1" && pwd)"
T="$ROOT/tools/fadenkarte"
cd "$ROOT"
python3 "$T/gen_lean.py" "$ROOT" "$OUT"
python3 - "$ROOT/RESEARCH_REGISTRY.json" "$OUT/headnames.txt" <<'PY'
import json,sys
heads=json.load(open(sys.argv[1]))['praemissen_klassen'];s=set()
for k in heads:
 n=k[5:] if k.startswith('data:') else k
 n=n[2:] if n.startswith('∀→') else n
 if n:s.add(n)
open(sys.argv[2],'w').write('\n'.join(sorted(s)))
PY
for f in DepGraph Klass Heads Discharge; do
  lake env lean -DmaxHeartbeats=0 "$OUT/$f.lean"
done
bash "$T/rev40/run_offline.sh" "$OUT" "$OUT/rev40_taxonomie"
