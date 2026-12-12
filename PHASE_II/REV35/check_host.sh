#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
out=CLEAN_HOST_LOGS/REV35
mkdir -p "$out"
python3 -B CLEAN_VERIFY.py
python3 - <<'PYANCHORS'
import hashlib,json,re
from pathlib import Path
r=json.loads(Path('RESEARCH_REGISTRY.json').read_text())
assert r['meta']['revision']==35
mods=r['meta']['release_rev35']['modules']
assert r['meta']['release_rev35']['theorem_count']==24
for m in mods:
    p=Path(m['path']);src=p.read_bytes();s=src.decode();lines=s.splitlines()
    assert hashlib.sha256(src).hexdigest()==m['source_sha256'],m['path']
    for d in m['main_declarations']:
        assert re.search(r'^theorem '+re.escape(d['name'].rsplit('.',1)[-1])+r'\b',lines[d['line']-1]),d
    for d in m['definitions']:
        assert re.search(r'^def '+re.escape(d['name'].rsplit('.',1)[-1])+r'\b',lines[d['line']-1]),d
print('PASS REV35 source anchors and per-module hashes')
PYANCHORS
python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
lean --version | grep -F 'version 4.35.0'
for mod in G760SigmaOneComprehension G761SigmaOneArithHierarchy G762NamedLocalEnergy; do
    lake build "Rootless_Global.$mod" > "$out/$mod.log" 2>&1 || { tail -150 "$out/$mod.log"; exit 1; }
done
lake build > "$out/build.log" 2>&1 || { tail -150 "$out/build.log"; exit 1; }
if grep -Ei 'declaration uses.*sorry|sorryAx' "$out"/{G760SigmaOneComprehension,G761SigmaOneArithHierarchy,G762NamedLocalEnergy,build}.log; then exit 1; fi
lake env lean tools/PhaseIIRev35Audit.lean > "$out/axioms.log" 2>&1 || { tail -150 "$out/axioms.log"; exit 1; }
cat "$out/axioms.log"
python3 - "$out/axioms.log" <<'PYAX'
import json,re,sys
from pathlib import Path
r=json.loads(Path('RESEARCH_REGISTRY.json').read_text())
expected={d['name'] for m in r['meta']['release_rev35']['modules'] for d in m['main_declarations']}
s=Path(sys.argv[1]).read_text()
assert re.search(r'PHASE II REV35 FAIL-CLOSED PASS: 3 modules, [0-9]+ constants',s)
assert not re.search(r'error:|sorryAx|declaration uses.*sorry',s,re.I)
found={}
for n,b in re.findall(r"'([^']+)' (depends on axioms:\s*\[[^\]]*\]|does not depend on any axioms)",s):
    assert n not in found,n
    axs=set(x.strip() for x in b.split('[',1)[1].rstrip(']').split(',') if x.strip()) if '[' in b else set()
    assert axs <= {'propext','Quot.sound'},(n,axs)
    found[n]=axs
assert set(found)==expected,(set(found)^expected)
print('PASS REV35 main theorem profiles:',len(found))
PYAX
printf 'CLEAN HOST CHECK PASS REV35 STEP\n'
