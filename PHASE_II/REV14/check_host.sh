#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
out=CLEAN_HOST_LOGS/REV14
mkdir -p "$out"
run() { local n="$1"; shift; "$@" 2>&1 | tee "$out/$n.log"; if grep -Ei 'declaration uses.*sorry|sorryAx' "$out/$n.log"; then return 1; fi; }
run versions bash -c 'lean --version && lake --version'
grep -F 'version 4.35.0' "$out/versions.log"
run integrity python3 -B CLEAN_VERIFY.py
run layers python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
lake build > "$out/build.log" 2>&1 || { tail -100 "$out/build.log"; exit 1; }
if grep -Ei 'declaration uses.*sorry|sorryAx' "$out/build.log"; then exit 1; fi
tail -6 "$out/build.log"
bash PHASE_II/REV14/check_axioms.sh
sha256sum "$out/versions.log" "$out/build.log" "$out/axioms.log"
printf 'CLEAN HOST CHECK PASS REV14 STEP (default build, new modules audited; full kernel re-check deferred)\n'
