#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
PHASE=${1:?Phase3_NNNN required}
[[ "$PHASE" =~ ^Phase3_[0-9]{4}$ ]]
OUT=$(realpath -m "${2:?fresh external output directory required}")
case "$OUT/" in "$PWD/"*) echo 'Output must be outside source tree' >&2; exit 2;; esac
[[ ! -e "$OUT" ]]
DIR="PHASE_III/$PHASE"
# The index is authoritative for coverage; topological order is derived from actual imports.
modules_raw=$(python3 -B tools/host/isolated_delta.py order "$PHASE")
mapfile -t MODULES <<< "$modules_raw"
((${#MODULES[@]}))
mkdir -p "$OUT/olean/$PHASE"
lake build Phase3_CompletionMilestone
lake env lean --version | tee "$OUT/lean-version.log"
grep -q '4\.35\.0' "$OUT/lean-version.log"
for m in "${MODULES[@]}"; do
  lake env bash -c 'export LEAN_PATH="$1${LEAN_PATH:+:$LEAN_PATH}"; shift; exec lean "$@"' _ "$OUT/olean" --root=PHASE_III -o "$OUT/olean/$PHASE/$m.olean" "$DIR/$m.lean" 2>&1 | tee "$OUT/$m.log"
done
guard_modules=()
for m in "${MODULES[@]}"; do guard_modules+=("$PHASE.$m"); done
python3 -B tools/host/make_guard.py "$OUT/NamedGuard.lean" "${guard_modules[@]}" --names "$DIR/CANDIDATE_INDEX.tsv"
lake env bash -c 'export LEAN_PATH="$1${LEAN_PATH:+:$LEAN_PATH}"; shift; exec lean "$@"' _ "$OUT/olean" "$OUT/NamedGuard.lean" 2>&1 | tee "$OUT/named_guard.log"
grep -F 'HOST GUARD PASS:' "$OUT/named_guard.log" >/dev/null
python3 -B tools/host/isolated_delta.py audit "$PHASE" "$OUT" | tee "$OUT/axioms.log"
(cd "$OUT"; sha256sum ./*.log > SHA256SUMS)
