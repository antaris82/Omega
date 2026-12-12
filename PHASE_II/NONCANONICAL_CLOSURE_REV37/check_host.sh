#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
out=CLEAN_HOST_LOGS/REV37
mkdir -p "$out"
python3 -B CLEAN_VERIFY.py
python3 -B PHASE_II/NONCANONICAL_CLOSURE_REV37/check_static.py
python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
lean --version | grep -F 'version 4.35.0'
lake build Rootless_Global.G766CompModulusDischarge > "$out/module.log" 2>&1 || { tail -120 "$out/module.log"; exit 1; }
lake build > "$out/build.log" 2>&1 || { tail -120 "$out/build.log"; exit 1; }
if grep -En '\bsorry\b|\badmit\b|Classical\.choice' Interfaces/LocalGlobalBridge/Rootless_Global/G766CompModulusDischarge.lean; then
    echo 'FAIL: unzulässiger Beweisersatz oder klassische Wahl im neuen Modul' >&2
    exit 1
fi
if grep -Ei 'declaration uses.*sorry|sorryAx' "$out/module.log" "$out/build.log"; then
    echo 'FAIL: sorry im Build' >&2
    exit 1
fi
lake env lean tools/PhaseIIRev37Audit.lean > "$out/axioms.log" 2>&1 || { tail -120 "$out/axioms.log"; exit 1; }
python3 - "$out/axioms.log" <<'PYAX'
from pathlib import Path
import re,sys
s=Path(sys.argv[1]).read_text()
expected={
    'LocalStar.Rootless.r37CompCauchy_modulus_of_lpo_uniqueBinary',
    'LocalStar.Rootless.r37CompModFree_of_complete_lpo_uniqueBinary',
    'LocalStar.Rootless.r37CompConverges_named',
    'LocalStar.Rootless.r37CompComplete_iff_modFree_of_lpo_uniqueBinary',
}
found={}
for name,desc in re.findall(r"'([^']+)' (depends on axioms: \[[^\]]*\]|does not depend on any axioms)",s):
    assert name not in found,name
    axioms=set(a.strip() for a in desc.split('[',1)[1].split(']',1)[0].split(',') if a.strip()) if '[' in desc else set()
    assert axioms <= {'propext','Quot.sound'},(name,axioms)
    found[name]=axioms
assert found.keys()==expected,(expected-found.keys(),found.keys()-expected)
assert not re.search(r'error:|sorryAx|Classical.choice',s,re.I)
print('FAIL-CLOSED PASS REV37: four new theorem axiom profiles',found)
PYAX
printf 'REV37 HOST KERNEL CHECK PASS\n'
