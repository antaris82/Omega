#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: host_check_candidate.sh /absolute/output-dir}"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
lean --version > "$OUT/lean_version.log"
# One Lean invocation; no nested audits or unrelated rebuilds.
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R71/CANDIDATES/R71C_OneEdgeReuse.lean > "$OUT/r71_candidate.log" 2>&1
python3 - "$OUT/r71_candidate.log" <<'PYCHK'
import re,sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
if 'error:' in s or 'sorryAx' in s or 'Classical.choice' in s:
    raise SystemExit('FAIL: error or forbidden axiom')
names=['r71G282Unit_edgeDrop','r71G282Unit_eq_r67C_U0']
for name in names:
    hits=[line for line in s.splitlines() if "'LocalStar.Rootless."+name+"'" in line and ('depends on axioms:' in line or 'does not depend on any axioms' in line)]
    assert len(hits)==1,(name,hits)
    if 'does not depend on any axioms' in hits[0]: continue
    m=re.search(r'depends on axioms: \[([^]]*)\]', hits[0]); assert m,(name,hits[0])
    assert set(t.strip() for t in m.group(1).split(',')) <= {'propext','Quot.sound'},(name,hits[0])
print('PASS R71 candidate: 2 theorems, approved axiom sets')
PYCHK
printf 'PASS R71 isolated candidate only; no lake integration, no full release\n' > "$OUT/CANDIDATE_PASS.txt"
(cd "$OUT" && sha256sum lean_version.log r71_candidate.log CANDIDATE_PASS.txt > SHA256SUMS)
