#!/usr/bin/env bash
# R253: original isolated runner superseded by explicit module imports.
echo "Isolated runner superseded by PHASE_II/CONSOLIDATION_R253/host_check_R253.sh; use the original archive for historical reproduction." >&2
exit 2
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'usage: host_check_R227.sh /absolute/logdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'output must be outside project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; printf "R227 FAIL at %s rc=%s\n" "$STAGE" "$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
D=PHASE_II/RESEARCH_R227_ANGLE_CLASSIFICATION
STAGE=exact_model
python3 -B "$D/R227_AngleClassification_exact.py" > "$OUT/model.log" 2>&1
STAGE=lean_candidate
cp "$D/R227_AngleEndpoints.lean" "$OUT/R227_Checked.lean"
while IFS= read -r name; do printf '\n#print axioms %s\n' "$name" >> "$OUT/R227_Checked.lean"; done < "$D/R227_ExpectedProfiles.txt"
lake env lean -DmaxHeartbeats=0 "$OUT/R227_Checked.lean" > "$OUT/lean.log" 2>&1
STAGE=axiom_validation
python3 -B "$D/validate_R227.py" "$OUT/lean.log" > "$OUT/validate.log" 2>&1
printf 'R227: 17 allowed profiles for endpoint modes and conditional decomposition; general rank-one model not kernel-proved.\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -maxdepth 1 -type f ! -name SHA256SUMS -printf '%f\0' | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
