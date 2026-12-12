#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=$(realpath -m "${1:?fresh external output directory required}")
case "$OUT/" in "$PWD/"*) echo 'Output must be outside source tree' >&2; exit 2;; esac
[[ ! -e "$OUT" ]]
mkdir -p "$OUT"
trap 'rc=$?; if ((rc)); then rm -f "$OUT/STAGED_PASS.txt"; fi' EXIT
BASE=PHASE_III/Phase3_0125/HOST_EVIDENCE/HOST_BASELINE_3.0124.json
# First integrate exactly the six already configured 3.0124 modules.
bash ./tools/host/host_incremental.sh "$OUT/integration" --baseline "$BASE" --premises --graph
# Then build both detached phases in one temporary core-only module environment.
# Do not import any downstream comparison module in this environment.
mkdir -p "$OUT/olean"
lake build Phase3_CompletionMilestone
lake env lean --version | tee "$OUT/lean-version.log"
grep -q '4\.35\.0' "$OUT/lean-version.log"
mods=()
: > "$OUT/guard_names.txt"
for phase in Phase3_0125 Phase3_0126; do
  dir="PHASE_III/$phase"
  order=$(python3 -B tools/host/isolated_delta.py order "$phase")
  mapfile -t modules <<< "$order"
  mkdir -p "$OUT/olean/$phase" "$OUT/$phase"
  for m in "${modules[@]}"; do
    lake env bash -c 'export LEAN_PATH="$1${LEAN_PATH:+:$LEAN_PATH}"; shift; exec lean "$@"' _ "$OUT/olean" --root=PHASE_III -o "$OUT/olean/$phase/$m.olean" "$dir/$m.lean" 2>&1 | tee "$OUT/$phase/$m.log"
    mods+=("$phase.$m")
  done
  python3 -B tools/host/isolated_delta.py audit "$phase" "$OUT/$phase" | tee "$OUT/$phase/axioms.log"
  tail -n +2 "$dir/CANDIDATE_INDEX.tsv" | cut -f3 >> "$OUT/guard_names.txt"
done
python3 -B tools/host/make_guard.py "$OUT/NamedGuard.lean" "${mods[@]}" --names "$OUT/guard_names.txt"
lake env bash -c 'export LEAN_PATH="$1${LEAN_PATH:+:$LEAN_PATH}"; shift; exec lean "$@"' _ "$OUT/olean" "$OUT/NamedGuard.lean" 2>&1 | tee "$OUT/named_guard.log"
grep -F 'HOST GUARD PASS:' "$OUT/named_guard.log" >/dev/null
if grep -E '(^warning:|error[:(]|sorryAx|Classical\.choice|declaration uses.*sorry)' "$OUT/named_guard.log"; then exit 1; fi
printf 'PASS staged core-only 3.0125 plus 3.0126; no production graph promotion of detached phases\n' > "$OUT/STAGED_PASS.txt"
(cd "$OUT"; find . -type f ! -name SHA256SUMS ! -path './olean/*' -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
