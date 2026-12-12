#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
python3 -B CLEAN_VERIFY.py
python3 -B PHASE_II/NONCANONICAL_CLOSURE_REV38/check_static.py
python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
lean --version | grep -F 'version 4.35.0'
lake build Rootless_Global.G767NoncanonicalConcreteDischarges
lake build
if grep -En '\b(sorry|admit)\b|Classical\.choice' Interfaces/LocalGlobalBridge/Rootless_Global/G767NoncanonicalConcreteDischarges.lean; then
    echo 'FAIL forbidden proof replacement' >&2
    exit 1
fi
out=CLEAN_HOST_LOGS/REV38
mkdir -p "$out"
lake env lean tools/PhaseIIRev38Audit.lean > "$out/axioms.log" 2>&1 || { tail -100 "$out/axioms.log"; exit 1; }
python3 - "$out/axioms.log" <<'PYAX'
import re,sys,csv
from pathlib import Path
s=Path(sys.argv[1]).read_text()
wanted={r['theorem'] for r in csv.DictReader(open('PHASE_II/NONCANONICAL_CLOSURE_REV38/AXIOM_EXPECTED_THEOREMS.tsv'),delimiter='\t')}
found={}
for n,a in re.findall(r"'([^']+)' (depends on axioms: \[[^\]]*\]|does not depend on any axioms)",s):
    assert n not in found,n
    ax=set(x.strip() for x in a.split('[',1)[1].split(']',1)[0].split(',') if x.strip()) if '[' in a else set()
    assert ax <= {'propext','Quot.sound'},(n,ax)
    found[n]=ax
assert set(found)==wanted,(wanted-set(found),set(found)-wanted)
assert not re.search('error:|sorryAx|Classical.choice',s,re.I)
print('REV38 FAIL-CLOSED AXIOMS PASS:',len(wanted))
PYAX
printf 'REV38 HOST CHECK PASS\n'
