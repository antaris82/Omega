#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
out=CLEAN_HOST_LOGS/REV36
mkdir -p "$out"
python3 -B CLEAN_VERIFY.py
python3 - <<'PYANCHORS'
import hashlib,json,re
from pathlib import Path
r=json.loads(Path('RESEARCH_REGISTRY.json').read_text())
assert r['meta']['revision']==36
mods=r['meta']['release_rev36']['modules']
assert r['meta']['release_rev36']['theorem_count']==14
for m in mods:
    p=Path(m['path']);src=p.read_bytes();s=src.decode();lines=s.splitlines()
    assert hashlib.sha256(src).hexdigest()==m['source_sha256'],m['path']
    for d in m['main_declarations']:
        assert re.search(r'^theorem '+re.escape(d['name'].rsplit('.',1)[-1])+r'\b',lines[d['line']-1]),d
    for d in m['definitions']:
        assert re.search(r'^(?:def|inductive) '+re.escape(d['name'].removeprefix('LocalStar.Rootless.'))+r'\b',lines[d['line']-1]),d
print('PASS REV36 source anchors and per-module hashes')
PYANCHORS
python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
lean --version | grep -F 'version 4.35.0'
for mod in G763MinimalRealTailContracts G764FiniteArithFormula G765PresentationBoundaries; do
    lake build "Rootless_Global.$mod" > "$out/$mod.log" 2>&1 || { tail -150 "$out/$mod.log"; exit 1; }
done
lake build > "$out/build.log" 2>&1 || { tail -150 "$out/build.log"; exit 1; }
if grep -Ei 'declaration uses.*sorry|sorryAx' "$out"/{G763MinimalRealTailContracts,G764FiniteArithFormula,G765PresentationBoundaries,build}.log; then exit 1; fi
lake env lean tools/PhaseIIRev36Audit.lean > "$out/axioms.log" 2>&1 || { tail -150 "$out/axioms.log"; exit 1; }
cat "$out/axioms.log"
python3 - "$out/axioms.log" <<'PYAX'
import json,re,sys
from pathlib import Path
r=json.loads(Path('RESEARCH_REGISTRY.json').read_text())
expected={d['name'] for m in r['meta']['release_rev36']['modules'] for d in m['main_declarations']}
s=Path(sys.argv[1]).read_text()
assert re.search(r'PHASE II REV36 FAIL-CLOSED PASS: 3 modules, [0-9]+ constants',s)
assert not re.search(r'error:|sorryAx|declaration uses.*sorry',s,re.I)
found={}
for n,b in re.findall(r"'([^']+)' (depends on axioms:\s*\[[^\]]*\]|does not depend on any axioms)",s):
    assert n not in found,n
    axs=set(x.strip() for x in b.split('[',1)[1].rstrip(']').split(',') if x.strip()) if '[' in b else set()
    assert axs <= {'propext','Quot.sound'},(n,axs)
    found[n]=axs
assert set(found)==expected,(set(found)^expected)
print('PASS REV36 main theorem profiles:',len(found))
PYAX
printf 'CLEAN HOST CHECK PASS REV36 STEP\n'
