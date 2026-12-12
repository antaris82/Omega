#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
out=CLEAN_HOST_LOGS/REV14
mkdir -p "$out"
lake env lean tools/PhaseIIRev14Audit.lean 2>&1 | tee "$out/axioms.log"
python3 - "$out/axioms.log" <<'PY'
import json,re,sys
from pathlib import Path
r=json.loads(Path('RESEARCH_REGISTRY.json').read_text())
expected={d['name'] for m in r['meta']['release_rev14']['modules'] for d in m['main_declarations']}
s=Path(sys.argv[1]).read_text()
assert re.search(r'PHASE II REV14 FAIL-CLOSED PASS: 2 modules, [0-9]+ constants',s)
assert not re.search(r'error:|sorryAx|declaration uses.*sorry',s,re.I)
found={}
for n,b in re.findall(r"'([^']+)' (depends on axioms:\s*\[[^\]]*\]|does not depend on any axioms)",s):
    assert n not in found,n
    a=set(x.strip() for x in b.split('[',1)[1].rstrip(']').split(',') if x.strip()) if '[' in b else set()
    assert a<={'propext','Quot.sound'},(n,a)
    found[n]=a
assert set(found)==expected,(set(found)^expected)
print('PASS REV14 main theorem profiles:',len(found))
PY
sha256sum "$out/axioms.log" Interfaces/LocalGlobalBridge/Rootless_Global/G733GreenPrimitiveDifference.lean Interfaces/LocalGlobalBridge/Rootless_Global/G734GreenOverlapAndDtNInverse.lean
