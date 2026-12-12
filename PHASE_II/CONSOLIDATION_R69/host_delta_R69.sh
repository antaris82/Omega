#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: host_delta_R69.sh /absolute/output-directory}"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B PHASE_II/CONSOLIDATION_R69/verify_R69.py > "$OUT/static_verify.log" 2>&1
lake build R203_R69PinnedLowerBound > "$OUT/delta_build.log" 2>&1
# Exactly ONE Lean run handles 1 previously host-checked theorem and 5 new candidates.
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R69/R69_OneAudit.lean > "$OUT/delta_axioms.log" 2>&1
python3 - "$OUT/delta_axioms.log" <<'PYCHK'
import re,sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
names=['LocalStar.Rootless.r68D_unrestricted_of_pinnedStrongComplete', 'LocalStar.Rootless.r69_haarAssembly_of_global', 'LocalStar.Rootless.r69_haarAssembly_of_pinnedStrong', 'LocalStar.Rootless.r69_pinnedStrong_of_scalar_and_haarAssembly', 'LocalStar.Rootless.r69_pinnedStrong_iff_scalar_and_haarAssembly', 'LocalStar.Rootless.r69_eachEdge_unique_of_scalar']
if 'error:' in s or 'sorryAx' in s or 'Classical.choice' in s: raise SystemExit('FAIL forbidden/error')
rows=[line for line in s.splitlines() if 'depends on axioms:' in line or 'does not depend on any axioms' in line]
assert len(rows)==len(names),(len(rows),len(names))
for name in names:
 hits=[r for r in rows if "'"+name+"'" in r]
 assert len(hits)==1,(name,hits)
 if 'does not depend on any axioms' in hits[0]:continue
 m=re.search(r'depends on axioms: \[([^]]*)\]',hits[0]);assert m,name
 assert not (set(x.strip() for x in m.group(1).split(','))-{'propext','Quot.sound'}),(name,hits[0])
print('PASS exact one-delta-audit:',len(names),'theorems')
PYCHK
printf 'PASS R69 DELTA: one target build, one axiom run, no full release\n' > "$OUT/INCREMENTAL_PASS.txt"
(cd "$OUT" && sha256sum *.log INCREMENTAL_PASS.txt > SHA256SUMS)
