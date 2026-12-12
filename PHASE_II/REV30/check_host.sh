#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
out=CLEAN_HOST_LOGS/REV30
mkdir -p "$out"
python3 -B CLEAN_VERIFY.py
python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
lean --version | grep -F 'version 4.35.0'
lake build Rootless_Global.G751LPOUniqueBinaryChoice > "$out/module.log" 2>&1 || { tail -100 "$out/module.log"; exit 1; }
lake build > "$out/build.log" 2>&1 || { tail -100 "$out/build.log"; exit 1; }
if grep -Ei 'declaration uses.*sorry|sorryAx' "$out/module.log" "$out/build.log"; then exit 1; fi
lake env lean tools/PhaseIIRev30Audit.lean > "$out/axioms.log" 2>&1 || { tail -100 "$out/axioms.log"; exit 1; }
cat "$out/axioms.log"
python3 - "$out/axioms.log" <<'PYAX'
import json,re,sys
from pathlib import Path
r=json.loads(Path('RESEARCH_REGISTRY.json').read_text())
assert r['meta']['revision']==30
m=r['meta']['release_rev30']['modules'][0]
expected={d['name'] for d in m['main_declarations']}
s=Path(sys.argv[1]).read_text()
assert re.search(r'PHASE II REV30 FAIL-CLOSED PASS: 1 modules, [0-9]+ constants',s)
assert not re.search(r'error:|sorryAx|declaration uses.*sorry',s,re.I)
found={}
for n,b in re.findall(r"'([^']+)' (depends on axioms:\s*\[[^\]]*\]|does not depend on any axioms)",s):
    assert n not in found,n
    a=set(x.strip() for x in b.split('[',1)[1].rstrip(']').split(',') if x.strip()) if '[' in b else set()
    assert a<={'propext','Quot.sound'},(n,a)
    found[n]=a
assert set(found)==expected,(set(found)^expected)
assert len(found)==10
print('PASS REV30 main theorem profiles:',len(found))
PYAX
printf 'CLEAN HOST CHECK PASS REV30 STEP\n'
