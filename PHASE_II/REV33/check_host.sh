#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
out=CLEAN_HOST_LOGS/REV33
mkdir -p "$out"
python3 -B CLEAN_VERIFY.py
python3 - <<'PYANCHORS'
import hashlib, json, re
from pathlib import Path
r=json.loads(Path('RESEARCH_REGISTRY.json').read_text())
assert r['meta']['revision'] == 33
assert r['meta']['release_rev33']['theorem_count'] == 26
for m in r['meta']['release_rev33']['modules']:
    p=Path(m['path'])
    src=p.read_bytes()
    assert hashlib.sha256(src).hexdigest() == m['source_sha256'],m['path']
    lines=src.decode().splitlines()
    for d in m['main_declarations']:
        ln=d['line']
        short=d['name'].rsplit('.',1)[-1]
        assert re.search(r'^theorem '+re.escape(short)+r'\b',lines[ln-1]), (m['path'],ln,d['name'])
print('PASS REV33 source anchors and per-module hashes')
PYANCHORS
python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
lean --version | grep -F 'version 4.35.0'
lake build Rootless_Global.G755FiniteArithHierarchy > "$out/G755FiniteArithHierarchy.log" 2>&1 || { tail -120 "$out/G755FiniteArithHierarchy.log"; exit 1; }
lake build Rootless_Global.G756FiniteArithChoiceStrength > "$out/G756FiniteArithChoiceStrength.log" 2>&1 || { tail -120 "$out/G756FiniteArithChoiceStrength.log"; exit 1; }
lake build Rootless_Global.G757EnergyTailLogicalDecision > "$out/G757EnergyTailLogicalDecision.log" 2>&1 || { tail -120 "$out/G757EnergyTailLogicalDecision.log"; exit 1; }
lake build > "$out/build.log" 2>&1 || { tail -120 "$out/build.log"; exit 1; }
if grep -Ei 'declaration uses.*sorry|sorryAx' "$out"/G755*.log "$out"/G756*.log "$out"/G757*.log "$out/build.log"; then exit 1; fi
lake env lean tools/PhaseIIRev33Audit.lean > "$out/axioms.log" 2>&1 || { tail -120 "$out/axioms.log"; exit 1; }
cat "$out/axioms.log"
python3 - "$out/axioms.log" <<'PYAX'
import json,re,sys
from pathlib import Path
r=json.loads(Path('RESEARCH_REGISTRY.json').read_text())
assert r['meta']['revision']==33
expected={d['name'] for m in r['meta']['release_rev33']['modules'] for d in m['main_declarations']}
s=Path(sys.argv[1]).read_text()
assert re.search(r'PHASE II REV33 FAIL-CLOSED PASS: 3 modules, [0-9]+ constants',s)
assert not re.search(r'error:|sorryAx|declaration uses.*sorry',s,re.I)
found={}
for n,b in re.findall(r"'([^']+)' (depends on axioms:\s*\[[^\]]*\]|does not depend on any axioms)",s):
    assert n not in found,n
    axioms=set(x.strip() for x in b.split('[',1)[1].rstrip(']').split(',') if x.strip()) if '[' in b else set()
    assert axioms <= {'propext','Quot.sound'},(n,axioms)
    found[n]=axioms
assert set(found)==expected,(set(found)^expected)
print('PASS REV33 main theorem profiles:',len(found))
PYAX
printf 'CLEAN HOST CHECK PASS REV33 STEP\n'
