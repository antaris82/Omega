#!/usr/bin/env bash
# Technical reproduction of HOST_0200. A new registry promotion is separate.
set -euo pipefail
cd "$(dirname "$0")/../.."
ROOT="$PWD"; OUT=$(realpath -m "${1:?fresh external output required}")
MODE=${2:-full}
[[ $# -le 2 && ( "$MODE" == full || "$MODE" == --native-only || "$MODE" == --comparison-only || "$MODE" == --comparison-build-only || "$MODE" == --comparison-scoped ) ]] || { echo 'Usage: full_0200_verification.sh OUTPUT [--native-only|--comparison-only|--comparison-build-only|--comparison-scoped]' >&2; exit 2; }
case "$OUT/" in "$ROOT/"*) echo 'Output must be outside source tree' >&2; exit 2;; esac
[[ ! -e "$OUT" ]] || { echo 'Use a fresh output directory' >&2; exit 2; }
mkdir -p "$OUT"
finish() {
  local rc=$?
  trap - EXIT
  if ((rc)); then
    rm -f "$OUT/TECHNICAL_PASS.txt" "$OUT/COMPARISON_PASS.txt" "$OUT/NATIVE_PASS.txt" "$OUT/COMPARISON_BUILD_PASS.txt" "$OUT/COMPARISON_SCOPED_PASS.txt"
    printf 'BLOCKED: exit %s\n' "$rc" > "$OUT/TECHNICAL_BLOCKED.txt"
  fi
  if ! (cd "$OUT"; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS); then
    rm -f "$OUT/TECHNICAL_PASS.txt" "$OUT/COMPARISON_PASS.txt" "$OUT/NATIVE_PASS.txt" "$OUT/COMPARISON_BUILD_PASS.txt" "$OUT/COMPARISON_SCOPED_PASS.txt"
    echo 'BLOCKED: evidence checksum generation failed' > "$OUT/TECHNICAL_BLOCKED.txt"
    exit 1
  fi
  exit "$rc"
}
trap finish EXIT
export LEAN_NUM_THREADS=1
unset LAKE_CHECK_EXPORT
printf 'step\telapsed_seconds\texit\n' > "$OUT/TIMINGS.tsv"
run() {
  local n="$1"; shift; local start=$SECONDS rc=0
  echo "=== $n ==="
  "$@" > "$OUT/$n.log" 2>&1 || rc=$?
  if ((rc==0)) && grep -Ei '(^error[:(]|declaration uses.*sorry|sorryAx)' "$OUT/$n.log" >/dev/null; then rc=1; fi
  if ((rc==0)) && grep -E '^warning:' "$OUT/$n.log" >/dev/null; then
    if [[ "$n" == comparison_export ]] && ! grep -E '^warning:' "$OUT/$n.log" | grep -Ev '^warning: (Kinematics|Dynamics)/' >/dev/null; then
      grep -E '^warning:' "$OUT/$n.log" >> "$OUT/vendor_warnings.txt"
    else rc=1; fi
  fi
  printf '%s\t%s\t%s\n' "$n" "$((SECONDS-start))" "$rc" >> "$OUT/TIMINGS.tsv"
  tail -n 8 "$OUT/$n.log"; return "$rc"
}
run preflight bash tools/host/preflight_0200.sh
if [[ "$MODE" == full || "$MODE" == --native-only ]]; then
run clean_static python3 -B CLEAN_VERIFY.py
run checkpoint_static python3 -B CHECKPOINT/verify_checkpoint.py
run default lake build
run native_endpoint_profiles python3 -B tools/host/check_0200_profiles.py --native-build-log "$OUT/default.log"
run check lake check
grep -F "Lean default kernel accepts the solution" "$OUT/check.log"
run all_libraries bash -c 'set -euo pipefail; libs=$(python3 -c '\''import tomllib; print("\n".join(x["name"] for x in tomllib.load(open("lakefile.toml","rb"))["lean_lib"]))'\''); while IFS= read -r lib; do lake build "$lib"; done <<< "$libs"'
run incremental bash tools/host/host_incremental.sh "$OUT/incremental" --baseline RECOVERY_EVIDENCE/HOST_0199R/run/integration/HOST_BASELINE.json --premises --graph
run audits lake build Audit ReleaseAudit LocalStarAudit ResearchAudit
run scope_prepare python3 -B tools/host/release_scope.py prepare "$OUT/phase3_scope"
run scope_audit lake env lean "$OUT/phase3_scope/IncrementalAudit.lean"
grep -E 'INCREMENTAL FAIL-CLOSED PASS: [1-9][0-9]* modules, [1-9][0-9]* constants' "$OUT/scope_audit.log"
run sector_audit lake env lean Verification/Audit/ResearchAudit/SectorConsolidation.lean
run layers python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
run exact_regressions bash -c 'set -euo pipefail; for f in PHASE_III/Phase3_*/EXACT_CHECK.py; do echo "=== $f ==="; python3 -B "$f"; done'
run prototype python3 -B PHASE_III/Phase3_0200/PROTOTYPE_CHECK.py
run graph_prepare python3 -B tools/fadenkarte/gen_lean.py "$ROOT" "$OUT/graph"
run graph lake env lean -DmaxHeartbeats=0 "$OUT/graph/DepGraph.lean"
run binders lake env lean -DmaxHeartbeats=0 "$OUT/graph/Klass.lean"
run graph_coverage python3 -B tools/host/release_scope.py graph "$OUT/graph/graph.tsv"
run global_exports bash tools/host/serial_exports/run.sh "$OUT/serial" "$OUT/graph/graph.tsv" 16
if [[ "$MODE" == --native-only ]]; then
  echo "PASS native technical reproduction; downstream independent replay NOT_RUN" | tee "$OUT/NATIVE_PASS.txt"
  exit 0
fi
fi
B="$ROOT/CONTINUUM_RESEARCH/MATHLIB_BRIDGE"
cd "$B"
# Check the exact host-confirmed comparison snapshot; the warning gate remains strict.
run comparison_baseline python3 -B tools/comparison_status.py
run comparison_source_before python3 -B tools/comparison_status.py --snapshot
start=$SECONDS; rc=0
lake build Kinematics Dynamics Bridge FoilCandidate > "$OUT/comparison_build.log" 2>&1 || rc=$?
printf 'comparison_build\t%s\t%s\n' "$((SECONDS-start))" "$rc" >> "$OUT/TIMINGS.tsv"
tail -n 8 "$OUT/comparison_build.log"
((rc==0))
if grep -Ei '(^error[:(]|declaration uses.*sorry|sorryAx)' "$OUT/comparison_build.log"; then exit 1; fi
python3 -B - "$OUT/comparison_build.log" "$OUT/vendor_warnings.txt" <<'PYWARN'
import re,sys
from pathlib import Path
warnings=[l for l in Path(sys.argv[1]).read_text().splitlines() if l.startswith('warning:')]
assert all(re.match(r'^warning: (Kinematics|Dynamics)/',l) for l in warnings), 'Non-vendor warnings are fatal'
Path(sys.argv[2]).write_text('\n'.join(warnings)+('\n' if warnings else ''))
print('Vendor warnings:',len(warnings),'(release gate remains strict)')
PYWARN
run comparison_endpoint_profiles python3 -B "$ROOT/tools/host/check_0200_profiles.py" --classical-build-log "$OUT/comparison_build.log"
run comparison_audit_prepare bash -c 'python3 -B tools/vendor_axiom_audit.py --foil > "$1"' _ "$OUT/ComparisonAxiomAudit.lean"
run comparison_audit lake env lean "$OUT/ComparisonAxiomAudit.lean"
grep -F 'Vendor axiom audit passed:' "$OUT/comparison_audit.log"
run comparison_source_after_build python3 -B tools/comparison_status.py --snapshot
cmp "$OUT/comparison_source_before.log" "$OUT/comparison_source_after_build.log"
if [[ -s "$OUT/vendor_warnings.txt" ]]; then
  echo 'BLOCKED: vendor warnings remain' >&2; exit 1
fi
if [[ "$MODE" == --comparison-build-only ]]; then
  echo 'PASS warning-free comparison build, 78 profiles and audit; independent checker NOT_RUN' | tee "$OUT/COMPARISON_BUILD_PASS.txt"
  exit 0
fi
if [[ "$MODE" == --comparison-scoped ]]; then
  run comparison_scoped bash "$ROOT/tools/host/comparison_scoped_replay.sh" "$OUT/scoped"
  run comparison_source_after python3 -B tools/comparison_status.py --snapshot
  cmp "$OUT/comparison_source_before.log" "$OUT/comparison_source_after.log"
  echo 'PASS scoped 78 endpoint proof-closure replay only; full comparison environment checker NOT_RUN' | tee "$OUT/COMPARISON_SCOPED_PASS.txt"
  exit 0
fi
# The nested package's ../.. path dependency is outside the lake-check sandbox.
# Use the exact default-target export half of the pinned Lake 4.35.0 checker.
# This is a trusted host build/export, not an isolated sandboxed source build.
# Source: lean4 v4.35.0 src/lake/Lake/CLI/Main.lean (lake.checkExport).
run comparison_export bash -c 'set -euo pipefail; LAKE_CHECK_EXPORT=1 LEAN_ABORT_ON_PANIC=1 lake check > "$1/comparison.ndjson"; test -s "$1/comparison.ndjson"' _ "$OUT"
run comparison_source_after python3 -B tools/comparison_status.py --snapshot
cmp "$OUT/comparison_source_before.log" "$OUT/comparison_source_after.log"
(cd "$OUT"; sha256sum comparison.ndjson comparison_source_before.log comparison_source_after.log > comparison_export.sha256)
run comparison_check env -u LAKE_CHECK_EXPORT lake check --from-export "$OUT/comparison.ndjson"
grep -F "Lean default kernel accepts the solution" "$OUT/comparison_check.log"
cd "$ROOT"
if [[ -s "$OUT/vendor_warnings.txt" ]]; then
  echo 'BLOCKED: vendor warnings remain; build and checker evidence retained' >&2; exit 1
fi
if [[ "$MODE" == full ]]; then
  echo 'PASS registered technical verification; review new evidence before promotion' | tee "$OUT/TECHNICAL_PASS.txt"
else
  echo 'PASS comparison-only verification; native full verification NOT_RUN' | tee "$OUT/COMPARISON_PASS.txt"
fi
