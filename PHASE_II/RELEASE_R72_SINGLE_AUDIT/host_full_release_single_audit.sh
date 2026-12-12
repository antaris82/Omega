#!/usr/bin/env bash
# R72 full consolidation milestone, *one* scope-limited axiom audit.
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
if [[ $# -ne 1 || "$1" != /* ]]; then
  echo 'Usage: bash PHASE_II/RELEASE_R72_SINGLE_AUDIT/host_full_release_single_audit.sh /absolute/output-directory' >&2
  exit 2
fi
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'ERROR output must be outside the project directory' >&2; exit 2;; esac
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
cd "$ROOT"
STAGE=setup
trap 'rc=$?; printf "INCOMPLETE stage=%s exit=%s\n" "$STAGE" "$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
rm -f "$OUT/RELEASE_PASS.txt" "$OUT/FAIL.txt" "$OUT/SHA256SUMS_ALL"
STAGE=toolchain
lean --version > "$OUT/lean_version.log"
grep -Fq 'version 4.35.0' "$OUT/lean_version.log"
STAGE=static_guard
python3 -B PHASE_II/RELEASE_R72_SINGLE_AUDIT/verify_release_plan.py > "$OUT/release_plan_verify.log" 2>&1
python3 -B PHASE_II/CONSOLIDATION_R72/verify_R72.py > "$OUT/r72_source_verify.log" 2>&1
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify_before.log" 2>&1
STAGE=one_full_build
# All defaultTargets exactly once, including changed R67C and transitive users.
lake build > "$OUT/lake_build.log" 2>&1
STAGE=one_kernel_check
lake check > "$OUT/lake_check.log" 2>&1
STAGE=one_axiom_audit
# No lake build Audit/ReleaseAudit/LocalStarAudit/ResearchAudit.
# Exactly one #print axioms process: 35 names from the *changed* R67C source.
lake env lean -DmaxHeartbeats=0 PHASE_II/RELEASE_R72_SINGLE_AUDIT/R72_ChangedSourceAudit.lean > "$OUT/one_axiom_audit.log" 2>&1
python3 -B PHASE_II/RELEASE_R72_SINGLE_AUDIT/check_single_audit.py "$OUT/one_axiom_audit.log" "$OUT/AXIOM_PROFILES.json" > "$OUT/axiom_validator.log" 2>&1
STAGE=environment_export
lake env lean -DmaxHeartbeats=0 tools/export/ExportDeps_All.lean > "$OUT/environment.tsv" 2> "$OUT/environment.err"
test ! -s "$OUT/environment.err"
python3 -B tools/export/check_export.py "$OUT/environment.tsv" > "$OUT/export_check.log" 2>&1
STAGE=fadenkarte_export
bash tools/fadenkarte/run.sh "$OUT/fadenkarte" > "$OUT/fadenkarte.log" 2>&1
STAGE=knowledge_projection
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py build > "$OUT/knowledge_build.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate > "$OUT/knowledge_validate.log" 2>&1
python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py > "$OUT/knowledge_tests_rev44.log" 2>&1
STAGE=final_integrity
python3 -B CLEAN_VERIFY.py > "$OUT/clean_verify_after.log" 2>&1
python3 -B PHASE_II/RELEASE_R72_SINGLE_AUDIT/verify_release_plan.py > "$OUT/release_plan_verify_after.log" 2>&1
STAGE=pass
printf 'R72 FULL MILESTONE PASS: lake build + lake check + ONE changed-source axiom audit + complete export; no four historical audits. Editorial NOT_READY.\n' > "$OUT/RELEASE_PASS.txt"
(cd "$OUT" && find . -type f ! -name 'SHA256SUMS_ALL' -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS_ALL)
echo 'PASS R72 full milestone, one targeted audit, current module export complete'
