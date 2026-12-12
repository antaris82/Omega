#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo "Usage: $0 /absolute/output_dir" >&2; exit 2; }
OUT="${1%/}"; case "$OUT/" in "$ROOT/"*) echo "Logs must be outside repository" >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"; cd "$ROOT"
rm -f "$OUT/PASS.txt" "$OUT/FAIL.txt"
STAGE=preflight
trap 'rc=$?; echo "FAIL stage=$STAGE rc=$rc" > "$OUT/FAIL.txt"; exit "$rc"' ERR
python3 -B CLEAN_VERIFY.py > "$OUT/preflight.log" 2>&1
STAGE=build
lake build R215_R90ModeFrame > "$OUT/build.log" 2>&1
STAGE=axioms
lake env lean -DmaxHeartbeats=0 PHASE_II/CONSOLIDATION_R90/R90_OneAudit.lean > "$OUT/axioms.log" 2>&1
STAGE=validate
python3 -B PHASE_II/CONSOLIDATION_R90/validate_R90.py "$OUT/axioms.log" > "$OUT/validate.log" 2>&1
printf 'R90 INCREMENTAL PASS (R215 target build + one axiom process, 6 profiles)\n' > "$OUT/PASS.txt"
(cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
