#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
[[ $# -eq 1 && "$1" = /* ]] || { echo 'usage: host_export_R218_kernel.sh /absolute/outdir' >&2; exit 2; }
OUT="${1%/}"
case "$OUT/" in "$ROOT/"*) echo 'output must be outside source project' >&2; exit 2;; esac
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
cd "$ROOT"
python3 -B PHASE_II/HAUPTFADEN_HILBERT_R79/R218_SOURCE_CURRENT/verify_r218_current.py
# Targeted builds of ten libraries only; NOT lake build, lake check, or full release.
lake build R209_R81SqrtHolder R210_R82SqrtTreeR R211_R84SqrtTotal R212_R85HaarEnergyNorm \
 R213_R87MetricComplexRoot R214_R89MetricConvergenceJBridge R215_R90ModeFrame R216_P55StageScale \
 R217_P55TernaryLift R218_P55Closed > "$OUT/build.log" 2>&1
python3 -B PHASE_II/HAUPTFADEN_HILBERT_R79/R218_SOURCE_CURRENT/make_targeted_kernel_export.py "$OUT"
lake env lean -DmaxHeartbeats=0 "$OUT/DepGraph_R218.lean" > "$OUT/lean_export.log" 2>&1
python3 -B PHASE_II/HAUPTFADEN_HILBERT_R79/R218_SOURCE_CURRENT/merge_targeted_kernel_export.py "$OUT"
(cd "$OUT" && find . -maxdepth 1 -type f ! -name SHA256SUMS -printf '%f\0' | LC_ALL=C sort -z | xargs -0 sha256sum > SHA256SUMS)
printf 'R218 CURRENT KERNEL T/V EXPORTED FROM HOST + ONE CURRENT KERNEL PREDECESSOR; duplicates deduplicated, targeted builds only.\n' > "$OUT/PASS.txt"
