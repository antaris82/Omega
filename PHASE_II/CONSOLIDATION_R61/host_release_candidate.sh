#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="${1:?Usage: bash PHASE_II/CONSOLIDATION_R61/host_release_candidate.sh /absolute/log-directory}"
mkdir -p "$OUT"
cd "$ROOT"
lean --version > "$OUT/lean_version.log"
python3 -B CLEAN_VERIFY.py > "$OUT/clean.log" 2>&1
lake build R194_R61ConstructiveEnergy > "$OUT/r194_build.log" 2>&1
for mod in TailTightScale HaarCauchySchwarz StarTriangle; do
  file="Interfaces/LocalGlobalBridge/ConsolidatedR61/${mod}.lean"
  lake env lean -DmaxHeartbeats=0 "$file" > "$OUT/axiom_${mod}.log" 2>&1
  if grep -Eq 'error\(|error:|sorryAx|Classical.choice' "$OUT/axiom_${mod}.log"; then
    echo "FAIL forbidden axiom or elaboration error in $mod" >&2; exit 1
  fi
done
for exact in  'r60_omegaRealTailTight_scale'  'r61C_lagR_nonneg' 'r61C_lagrange' 'r61C_sumRL_cauchySchwarz'  'r60_haarPair_square_le_energyProduct_of_finite'  'r61C_primitiveCross_cauchySchwarz' 'r61C_haarPair_cauchySchwarz'  'r60_starTriangle_offdiag_of_three_distinct'; do
  if ! grep -Fq "'$exact' depends on axioms: [propext, Quot.sound]" "$OUT"/axiom_*.log &&      ! grep -Fq "'LocalStar.Rootless.$exact' depends on axioms: [propext, Quot.sound]" "$OUT"/axiom_*.log; then
      echo "FAIL axiom query missing: $exact" >&2; exit 1
  fi
done
lake build > "$OUT/full_build.log" 2>&1
lake check > "$OUT/lake_check.log" 2>&1
lake build Audit ReleaseAudit LocalStarAudit ResearchAudit > "$OUT/audits.log" 2>&1
# Fresh exporter outside project: only after all .olean files are built.
lake env lean -DmaxHeartbeats=0 tools/export/ExportDeps_All.lean > "$OUT/environment.tsv" 2> "$OUT/environment.err"
python3 -B tools/export/check_export.py "$OUT/environment.tsv" > "$OUT/export_check.log" 2>&1
bash tools/fadenkarte/run.sh "$OUT/fadenkarte" > "$OUT/fadenkarte.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py build > "$OUT/knowledge_build.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$OUT/knowledge_validate.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py > "$OUT/rev44.log" 2>&1
printf 'PASS R61 candidate full host release and refreshed export (editorial gate remains NOT_READY)\n' | tee "$OUT/PASS.txt"
