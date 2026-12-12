#!/usr/bin/env bash
# Isolated kernel candidate test. ONE Lean run, one axiom check, no full build/audits.
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
if [[ $# -ne 1 || "$1" != /* ]]; then
  echo 'Usage: bash PHASE_II/RESEARCH_R73_HILBERT/host_check_R73.sh /absolute/output-directory' >&2
  exit 2
fi
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'ERROR output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
cd "$ROOT"
trap 'rc=$?; printf "FAIL stage=%s exit=%s\n" "${STAGE:-unknown}" "$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt" "$OUT/SHA256SUMS"
STAGE=preflight
python3 -B PHASE_II/RESEARCH_R73_HILBERT/verify_R73.py > "$OUT/preflight.log" 2>&1
STAGE=lean_version
lean --version > "$OUT/lean_version.log"
grep -Fq 'version 4.35.0' "$OUT/lean_version.log"
STAGE=one_kernel_and_axiom_run
lake env lean -DmaxHeartbeats=0 PHASE_II/RESEARCH_R73_HILBERT/CANDIDATES/R73_HilbertBridges.lean > "$OUT/one_audit.log" 2>&1
STAGE=validate_exact_axiom_profile
python3 -B PHASE_II/RESEARCH_R73_HILBERT/check_one_audit.py "$OUT/one_audit.log" "$OUT/AXIOM_PROFILES.json" > "$OUT/axiom_validator.log" 2>&1
STAGE=pass
printf 'R73 INCREMENTAL CANDIDATES PASS: one Lean process, exactly 15 new declaration profiles; no complete Lake build.\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
echo 'PASS R73 isolated candidate proofs and single axiom run'
