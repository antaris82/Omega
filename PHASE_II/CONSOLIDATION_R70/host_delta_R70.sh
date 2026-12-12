#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: host_delta_R70.sh /absolute/output-directory}"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B PHASE_II/CONSOLIDATION_R70/verify_R70.py > "$OUT/static_verify.log" 2>&1
lake build R204_R70UniqueChoice > "$OUT/delta_build.log" 2>&1
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R70/R70_OneAudit.lean > "$OUT/delta_axioms.log" 2>&1
python3 - "$OUT/delta_axioms.log" <<'PYCHK'
import re,sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
names=['r69_haarAssembly_of_global', 'r69_haarAssembly_of_pinnedStrong', 'r69_pinnedStrong_of_scalar_and_haarAssembly', 'r69_pinnedStrong_iff_scalar_and_haarAssembly', 'r69_eachEdge_unique_of_scalar', 'r69C_globalAssembly_of_uniqueChoice', 'r69C_globalPinned_iff_scalar_of_uniqueChoice', 'r69C_pinnedStrong_iff_scalar_of_uniqueChoice', 'r70_truncationData_iff_namedSup', 'r70_haarComplete_of_scalar_uniqueChoice_namedSup', 'r70_haarComplete_requires_namedSup']
if 'error:' in s or 'sorryAx' in s or 'Classical.choice' in s: raise SystemExit('FAIL forbidden/error')
rows=[line for line in s.splitlines() if 'depends on axioms:' in line or 'does not depend on any axioms' in line]
assert len(rows)==len(names),(len(rows),len(names))
for name in names:
 hits=[row for row in rows if "'LocalStar.Rootless."+name+"'" in row]
 assert len(hits)==1,(name,hits)
 if 'does not depend on any axioms' in hits[0]: continue
 m=re.search(r'depends on axioms: \[([^]]*)\]',hits[0]);assert m,name
 assert set(x.strip() for x in m.group(1).split(',')) <= {'propext','Quot.sound'},(name,hits[0])
print('PASS R70: one delta audit,',len(names),'theorems')
PYCHK
printf 'PASS R70 DELTA: one target build, one axiom run; NO full release\n' > "$OUT/INCREMENTAL_PASS.txt"
(cd "$OUT" && sha256sum *.log INCREMENTAL_PASS.txt > SHA256SUMS)
