#!/usr/bin/env bash
# One audit source, one audit execution. Only new/modified mathematical modules.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: host_delta_R68.sh /absolute/log-directory}"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B PHASE_II/CONSOLIDATION_R68/verify_R68.py > "$OUT/static_verify.log" 2>&1
# A full source scan is not repeated in every incremental host run.
# Run CLEAN_VERIFY.py separately at a consolidation milestone.
lake build R202_R68PinnedLimits > "$OUT/delta_build.log" 2>&1
# Exactly one Lean audit run for exactly the five new declarations.
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R68/R68_DeltaAxioms.lean > "$OUT/delta_axioms.log" 2>&1
python3 - "$OUT/delta_axioms.log" <<'PYCHK'
import re,sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
names=['LocalStar.Rootless.r67D_limitWithTruncation_yields_classLimit', 'LocalStar.Rootless.r67D_haarClassComplete_iff_pinnedLimitWithTruncation', 'LocalStar.Rootless.r68C_pinnedLimit_of_haarClasses_tailTight', 'LocalStar.Rootless.r68C_pinnedLimit_truncationData_of_choice', 'LocalStar.Rootless.r68C_haarClassComplete_iff_pinnedLimit_of_choice']
if 'error:' in s or 'sorryAx' in s or 'Classical.choice' in s: raise SystemExit('FAIL forbidden/error in delta audit')
rows=[l for l in s.splitlines() if 'depends on axioms:' in l or 'does not depend on any axioms' in l]
if len(rows)!=len(names): raise SystemExit(f'FAIL axiom count {len(rows)}/{len(names)}')
for name in names:
 hits=[r for r in rows if "'"+name+"'" in r]
 if len(hits)!=1: raise SystemExit('FAIL absent/duplicate '+name)
 if 'does not depend on any axioms' in hits[0]:continue
 match=re.search(r'depends on axioms: \[([^]]*)\]',hits[0]);assert match,name
 if set(x.strip() for x in match.group(1).split(','))-{'propext','Quot.sound'}:raise SystemExit('FAIL disallowed '+name)
print('PASS single delta axiom audit: 5 exact declarations')
PYCHK
printf 'PASS R68 INCREMENTAL: target build + one 5-theorem axiom audit; not full release\n' > "$OUT/INCREMENTAL_PASS.txt"
(cd "$OUT" && sha256sum *.log INCREMENTAL_PASS.txt > SHA256SUMS)
