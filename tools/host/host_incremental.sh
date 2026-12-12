#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=$(realpath -m "${1:?external fresh output directory required}")
case "$OUT/" in "$PWD/"*) echo 'Output must be outside source tree' >&2; exit 2;; esac
if [[ -e "$OUT" ]]; then echo 'Use a fresh output directory (prevents stale PASS evidence)' >&2; exit 2; fi
mkdir -p "$OUT"
trap 'rc=$?; if ((rc)); then rm -f "$OUT/HOST_PASS.txt" "$OUT/HOST_BASELINE.json"; fi' EXIT
printf 'step\telapsed_seconds\texit\n' > "$OUT/TIMINGS.tsv"
run() {
  local n="$1"; shift; local start=$SECONDS rc=0
  echo "== $n"; "$@" >"$OUT/$n.log" 2>&1 || rc=$?
  if ((rc==0)) && grep -Ei '((^|[[:space:]])error[:(]|declaration uses.*sorry|sorryAx)' "$OUT/$n.log" >/dev/null; then rc=1; fi
  if ((rc==0)) && grep -E '^warning:' "$OUT/$n.log" >/dev/null; then
    echo "FAIL warnings in $n.log" >&2; rc=1
  fi
  printf '%s\t%s\t%s\n' "$n" "$((SECONDS-start))" "$rc" >> "$OUT/TIMINGS.tsv"
  tail -8 "$OUT/$n.log"; return "$rc"
}
run versions bash -c 'lean --version && lake --version'
grep -F 'version 4.35.0' "$OUT/versions.log" >/dev/null
grep -F 'eb6cafb729' "$OUT/versions.log" >/dev/null
run plan python3 -B tools/host/plan_incremental.py "$OUT" "${@:2}"
cp "$OUT/PLAN.json" "$OUT/PLAN_BEFORE.json"
(cd "$OUT"; sha256sum SOURCE_SNAPSHOT.json > SOURCE_BEFORE.sha256)
run default_build lake build
mapfile -t libs < "$OUT/optional_libraries.txt"
if ((${#libs[@]})); then run affected_optional lake build "${libs[@]}"; fi
count=$(wc -l < "$OUT/math_modules.txt")
if ((count)); then
  run delta_axioms lake env lean "$OUT/IncrementalAudit.lean"
  grep -E "INCREMENTAL FAIL-CLOSED PASS: $count modules, [1-9][0-9]* constants" "$OUT/delta_axioms.log" >/dev/null
  # The stronger detached guard is limited to indexed Phase III math modules.
  mapfile -t guard_modules < <(grep '^Phase3_' "$OUT/math_modules.txt" || true)
  if ((${#guard_modules[@]})); then
    python3 -B - "$OUT/guard_names.txt" "${guard_modules[@]}" <<'PYGUARD'
import sys,json
sys.path.insert(0,'tools/host')
from check_candidate_coverage import candidate_expectations, source_inventory
a,_=candidate_expectations(source_inventory(),set(sys.argv[2:]))
assert a
open(sys.argv[1],'w').write('\n'.join(sorted(a))+'\n')
PYGUARD
    run guard_generate python3 -B tools/host/make_guard.py "$OUT/NamedGuard.lean" "${guard_modules[@]}" --names "$OUT/guard_names.txt"
    run named_guard lake env lean "$OUT/NamedGuard.lean"
    grep -F 'HOST GUARD PASS:' "$OUT/named_guard.log" >/dev/null
  fi
fi
if [[ -f "$OUT/DeltaPremiseIndex.lean" ]]; then
  # DeltaPremiseIndex imports the complete inventory, including optional libraries.
  run premise_libraries bash -c 'set -euo pipefail; libs=$(python3 -c '\''import tomllib; print("\n".join(x["name"] for x in tomllib.load(open("lakefile.toml","rb"))["lean_lib"]))'\''); while IFS= read -r lib; do lake build "$lib"; done <<< "$libs"'
  run delta_premises lake env lean "$OUT/DeltaPremiseIndex.lean"
  run delta_premises_coverage python3 -B tools/host/check_delta_premises.py "$OUT"
fi
if ((count)) && python3 -B -c 'import json,sys;sys.exit(0 if json.load(open(sys.argv[1]))["graph_export_requested"] else 1)' "$OUT/PLAN.json"; then
  run graph_delta_prepare python3 -B tools/fadenkarte/gen_lean.py "$PWD" "$OUT/graph_delta" "$OUT/math_modules.txt"
  run graph_delta_export lake env lean -DmaxHeartbeats=0 "$OUT/graph_delta/DepGraph.lean"
  run graph_delta_coverage python3 -B tools/host/check_delta_graph.py "$OUT"
fi
# Direct edits to technical audit sources require a release/update check;
# dependents that are merely rebuilt are accounted for by Lake.
python3 -B - "$OUT/PLAN.json" <<'PY'
import json,sys
p=json.load(open(sys.argv[1])); assert not (set(p['changed']) & set(p['technical_audits'])), 'Audit implementation changed: release/update required'
PY
run final_plan python3 -B tools/host/plan_incremental.py "$OUT" "${@:2}"
cmp "$OUT/PLAN.json" "$OUT/PLAN_BEFORE.json"
(cd "$OUT"; sha256sum -c SOURCE_BEFORE.sha256)
python3 -B - "$OUT/SOURCE_SNAPSHOT.json" "$OUT/HOST_BASELINE.json" <<'PY2'
import json,sys
p=json.load(open(sys.argv[1])); p['baseline_kind']='INCREMENTAL_HOST_CONFIRMED'; open(sys.argv[2],'w').write(json.dumps(p,indent=2)+'\n')
PY2
printf 'PASS incremental Lake build and affected mathematical axiom audit; global full exports NOT_RUN; optional scoped exports see PLAN.json; last full release unchanged\n' | tee "$OUT/HOST_PASS.txt"
(cd "$OUT"; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
