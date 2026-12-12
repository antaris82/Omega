#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
out=CLEAN_HOST_LOGS/REV31
mkdir -p "$out"
python3 -B CLEAN_VERIFY.py
python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
python3 -I -B PHASE_II/REV31/model.py
lean --version | grep -F 'version 4.35.0'
for mod in Rootless_Global.G752DecidableWitnessSelection Rootless_Global.G753RestrictedComparisonsAndEnergyModuli; do
  lake build "$mod" > "$out/${mod##*.}.log" 2>&1 || { tail -110 "$out/${mod##*.}.log"; exit 1; }
done
lake build > "$out/build.log" 2>&1 || { tail -110 "$out/build.log"; exit 1; }
if grep -Ei 'declaration uses.*sorry|sorryAx' "$out"/G752*.log "$out"/G753*.log "$out"/build.log; then exit 1; fi
lake env lean tools/PhaseIIRev31Audit.lean > "$out/axioms.log" 2>&1 || { tail -110 "$out/axioms.log"; exit 1; }
cat "$out/axioms.log"
python3 - "$out/axioms.log" <<'PYAX'
import json,re,sys
from pathlib import Path
r=json.loads(Path('RESEARCH_REGISTRY.json').read_text())
assert r['meta']['revision']==31
expected={d['name'] for m in r['meta']['release_rev31']['modules'] for d in m['main_declarations']}
s=Path(sys.argv[1]).read_text()
assert re.search(r'PHASE II REV31 FAIL-CLOSED PASS: 2 modules, [0-9]+ constants',s)
assert not re.search(r'error:|sorryAx|declaration uses.*sorry',s,re.I)
found={}
for n,b in re.findall(r"'([^']+)' (depends on axioms:\s*\[[^\]]*\]|does not depend on any axioms)",s):
    assert n not in found,n
    axioms=set(x.strip() for x in b.split('[',1)[1].rstrip(']').split(',') if x.strip()) if '[' in b else set()
    assert axioms<={'propext','Quot.sound'},(n,axioms)
    found[n]=axioms
assert set(found)==expected, (set(found)^expected)
print('PASS REV31 main theorem profiles:',len(found))
PYAX
printf 'CLEAN HOST CHECK PASS REV31 STEP\n'
