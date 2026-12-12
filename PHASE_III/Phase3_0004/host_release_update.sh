#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=$(realpath -m "${1:?external output directory required}")
RELEASE_ID=${2:-manual-release}
case "$OUT/" in "$PWD/"*) echo 'Output must be outside source tree' >&2; exit 2;; esac
if [[ -e "$OUT" ]]; then echo 'Use a fresh output directory' >&2; exit 2; fi
mkdir -p "$OUT"
trap 'rc=$?; if ((rc)); then rm -f "$OUT/HOST_PASS.txt" "$OUT/HOST_BASELINE.json"; fi' EXIT
printf 'step\telapsed_seconds\texit\n' > "$OUT/TIMINGS.tsv"
run() { local n="$1"; shift; echo "== $n"; local rc=0 start=$SECONDS; "$@" >"$OUT/$n.log" 2>&1 || rc=$?; printf '%s\t%s\t%s\n' "$n" "$((SECONDS-start))" "$rc" >> "$OUT/TIMINGS.tsv"; tail -8 "$OUT/$n.log"; if (( rc != 0 )); then echo "STOP $n exit=$rc"; return "$rc"; fi; if grep -Ei '((^|[[:space:]])error[:(]|declaration uses.*sorry|sorryAx)' "$OUT/$n.log" >/dev/null; then echo "FAIL diagnostics $n"; return 1; fi; }
run integrity python3 -B CLEAN_VERIFY.py
run versions bash -c 'lean --version && lake --version && python3 --version'
grep -F '4.35.0' "$OUT/versions.log" >/dev/null
run layers python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
run phase3_build lake build Phase3_CompletionMilestone
run default_build lake build
run check lake check
run audits lake build Audit ReleaseAudit LocalStarAudit ResearchAudit
mapfile -t libs < <(python3 -c 'import tomllib; print("\n".join(x["name"] for x in tomllib.load(open("lakefile.toml","rb"))["lean_lib"]))')
[[ ${#libs[@]} -gt 0 ]]
run all_libraries lake build "${libs[@]}"
run phase3_scope python3 -B tools/host/release_scope.py prepare "$OUT/phase3_scope"
count=$(wc -l < "$OUT/phase3_scope/math_modules.txt")
run phase3_audit lake env lean "$OUT/phase3_scope/IncrementalAudit.lean"
grep -E "INCREMENTAL FAIL-CLOSED PASS: $count modules, [1-9][0-9]* constants" "$OUT/phase3_audit.log" >/dev/null
run sector_audit lake env lean Verification/Audit/ResearchAudit/SectorConsolidation.lean
grep -E 'R253 SECTOR FAIL-CLOSED PASS: 84 modules, [0-9]+ constants' "$OUT/sector_audit.log" >/dev/null
for f in PHASE_III/Phase3_*/EXACT_CHECK.py; do run "$(basename "$(dirname "$f")")_exact" python3 -B "$f"; done
run knowledge python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate
run rev44 python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py
run environment_export lake env lean tools/export/ExportDeps_All.lean
grep -F 'FULL PROJECT AXIOMS PASS:' "$OUT/environment_export.log" >/dev/null
run export_coverage python3 -B tools/export/check_export.py "$OUT/environment_export.log"
run phase3_coverage python3 -B tools/host/release_scope.py environment "$OUT/environment_export.log"
run premise_prepare python3 -B tools/premise_index.py --prepare "$OUT/PremiseIndex.lean"
run premise_export lake env lean "$OUT/PremiseIndex.lean"
cp "$OUT/premise_export.log" "$OUT/premises.tsv"
run premise_registry python3 -B tools/premise_index.py --export "$OUT/premises.tsv" --host-confirmed --environment "$OUT/environment_export.log" --output "$OUT/RESEARCH_REGISTRY_HOST_CANDIDATE.json"
run graph_prepare python3 -B tools/fadenkarte/gen_lean.py "$PWD" "$OUT"
run graph_export lake env lean -DmaxHeartbeats=0 "$OUT/DepGraph.lean"
run faden_binders lake env lean -DmaxHeartbeats=0 "$OUT/Klass.lean"
run phase3_graph_coverage python3 -B tools/host/release_scope.py graph "$OUT/graph.tsv"
run final_integrity python3 -B CLEAN_VERIFY.py
run release_baseline python3 -B tools/host/release_baseline.py "$OUT" "$RELEASE_ID"
printf 'PASS Phase III milestone build, audits, actual exports; knowledge promotion and Rev48 semantic review pending\n' | tee "$OUT/HOST_PASS.txt"
(cd "$OUT"; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
