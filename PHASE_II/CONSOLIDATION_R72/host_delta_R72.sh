#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: host_delta_R72.sh /absolute/output-dir}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B PHASE_II/CONSOLIDATION_R72/verify_R72.py > "$OUT/static_verify.log" 2>&1
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify.log" 2>&1
# Exactly one targeted build: R204 transitively rebuilds changed R67C and users.
lake build R204_R70UniqueChoice > "$OUT/target_build.log" 2>&1
# Exactly one (delta-only) axiom-query invocation.
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R72/R72_OneAudit.lean > "$OUT/delta_axioms.log" 2>&1
python3 - "$OUT/delta_axioms.log" <<'PYCHK'
import re, sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
if 'error:' in s or 'sorryAx' in s or 'Classical.choice' in s:
    raise SystemExit('FAIL error or forbidden axiom')
names=['r67C_U0','r67C_U0_drop','r67C_U0_energy_le','r67C_U0_haarRep','r67C_unrestrictedCompleteness_of_haarClassComplete','r67C_haarClassComplete_sandwich','r68D_unrestricted_of_pinnedStrongComplete']
rows=[l for l in s.splitlines() if 'depends on axioms:' in l or 'does not depend on any axioms' in l]
assert len(rows)==len(names), (len(rows),len(names),rows)
for name in names:
    hits=[r for r in rows if "'LocalStar.Rootless."+name+"'" in r]
    assert len(hits)==1,(name,hits)
    if 'does not depend on any axioms' in hits[0]: continue
    m=re.search(r'depends on axioms: \[([^]]*)\]',hits[0])
    assert m,(name,hits[0])
    assert set(x.strip() for x in m.group(1).split(',')) <= {'propext','Quot.sound'},(name,hits[0])
print('PASS R72: 7 approved transitive axiom profiles, one audit process')
PYCHK
printf 'R72 DELTA PASS ONLY (target R204, one audit); no whole-project release check\n' > "$OUT/INCREMENTAL_PASS.txt"
(cd "$OUT" && sha256sum *.log INCREMENTAL_PASS.txt > SHA256SUMS)
