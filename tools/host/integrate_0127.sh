#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
ROOT="$PWD"
WORK=$(realpath -m "${1:?fresh external integration worktree}")
OUT=$(realpath -m "${2:?fresh external output directory}")
[[ ! -e "$WORK" && ! -e "$OUT" ]]
case "$OUT/" in "$WORK/"*|"$ROOT/"*) echo 'Output must be external' >&2; exit 2;; esac
python3 -B tools/host/prepare_0127.py "$WORK" "${@:3}"
mkdir -p "$OUT"
cd "$WORK"
# The scoped exporter requires all registered oleans, including optional libraries.
mapfile -t libs < <(python3 -c 'import tomllib; print("\n".join(x["name"] for x in tomllib.load(open("lakefile.toml","rb"))["lean_lib"]))')
((${#libs[@]}))
lake build "${libs[@]}" 2>&1 | tee "$OUT/all_libraries.log"
if grep -E '^warning:|^error:|declaration uses.*sorry|sorryAx' "$OUT/all_libraries.log"; then exit 1; fi
bash tools/host/host_incremental.sh "$OUT/integration" --baseline PHASE_III/Phase3_0127/HOST_EVIDENCE/HOST_BASELINE_3.0126.json --premises --graph
bash tools/host/isolated_delta.sh Phase3_0127 "$OUT/delta"
printf 'PASS core integration 3.0125/26 and detached 3.0127; comparison rebuild and knowledge merge still pending\n' > "$OUT/CORE_INTEGRATION_PASS.txt"
