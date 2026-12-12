#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
OLEANS=$(realpath "${1:?isolated candidate olean path}")
OUT=$(realpath -m "${2:?fresh external output directory}")
case "$OUT/" in "$PWD/"*) exit 2;; esac
[[ ! -e "$OUT" ]]
mkdir -p "$OUT"
lake env bash -c 'export LEAN_PATH="$1${LEAN_PATH:+:$LEAN_PATH}"; shift; exec lean "$@"' _ "$OLEANS" CONTINUUM_RESEARCH/TOP_DOWN/ClassicDischarge.lean 2>&1 | tee "$OUT/ClassicDischarge.log"
python3 -B - "$OUT/ClassicDischarge.log" <<'PY'
import re,sys,pathlib
s=pathlib.Path(sys.argv[1]).read_text(); p=pathlib.Path('CONTINUUM_RESEARCH/TOP_DOWN/ClassicDischarge.lean').read_text()
assert not re.search(r'\b(?:warning:|error[:(]|sorryAx|ofReduceBool)',s)
expected=set(re.findall(r'^#print axioms ([\w.]+)$',p,re.M))
rows=re.findall(r"^'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",s,re.M)
assert len(rows)==len(expected)==6 and {x[0] for x in rows}==expected
for n,_,a in rows:assert set(filter(None,(x.strip() for x in a.split(','))))<={'propext','Quot.sound','Classical.choice'},(n,a)
print('PASS separate classical axiom profiles',len(rows))
PY
