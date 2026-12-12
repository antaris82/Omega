#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
ROOT="$PWD"; OUT=$(realpath -m "${1:?fresh external output required}")
case "$OUT/" in "$ROOT/"*) echo 'Output must be outside source tree' >&2; exit 2;; esac
[[ ${2:-} == '' || ${2:-} == --native-only ]]
[[ ! -e "$OUT" ]]; mkdir -p "$OUT"
export LEAN_NUM_THREADS=1
python3 -B tools/host/check_0200_profiles.py --static
bash tools/host/isolated_delta.sh Phase3_0200 "$OUT/native"
if [[ ${2:-} == --native-only ]]; then
  python3 -B tools/host/check_0200_profiles.py "$OUT" --native-only | tee "$OUT/profiles.log"
  echo 'PASS native isolated replay only; classical replay not run'
else
  B="$ROOT/CONTINUUM_RESEARCH/MATHLIB_BRIDGE"
  order=$(python3 -B tools/host/check_0200_profiles.py --order)
  mapfile -t modules <<< "$order"
  mkdir -p "$OUT/classical/olean/FoilCandidate"
  cd "$B"
  lake build Kinematics Dynamics Bridge 2>&1 | tee "$OUT/classical/base_build.log"
  for m in "${modules[@]}"; do
    lake env bash -c 'export LEAN_PATH="$1:$2${LEAN_PATH:+:$LEAN_PATH}"; shift 2; exec lean "$@"' _ \
      "$OUT/classical/olean" "$OUT/native/olean" --root="$B" \
      -o "$OUT/classical/olean/FoilCandidate/$m.olean" "$B/FoilCandidate/$m.lean" \
      2>&1 | tee "$OUT/classical/$m.log"
  done
  python3 -B tools/vendor_axiom_audit.py --foil-only > "$OUT/classical/FoilAudit.lean"
  lake env bash -c 'export LEAN_PATH="$1:$2${LEAN_PATH:+:$LEAN_PATH}"; shift 2; exec lean "$@"' _ \
    "$OUT/classical/olean" "$OUT/native/olean" "$OUT/classical/FoilAudit.lean" \
    2>&1 | tee "$OUT/classical/FoilAudit.log"
  grep -F 'Vendor axiom audit passed:' "$OUT/classical/FoilAudit.log"
  if grep -Ei '(^error[:(]|^warning:|declaration uses.*sorry|sorryAx)' "$OUT/classical/base_build.log" "$OUT/classical/FoilAudit.log"; then exit 1; fi
  cd "$ROOT"
  python3 -B tools/host/check_0200_profiles.py "$OUT" | tee "$OUT/profiles.log"
  sha256sum CLEAN_MANIFEST.tsv > "$OUT/SOURCE_MANIFEST.sha256"
  echo 'PASS full isolated 0200 replay; productive registration requires separate incremental host build' | tee "$OUT/REPLAY_PASS.txt"
fi
(cd "$OUT"; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
