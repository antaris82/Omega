#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
ROOT="$PWD"
OUT="$(mkdir -p "${1:-CLEAN_HOST_LOGS/R253}" && cd "${1:-CLEAN_HOST_LOGS/R253}" && pwd)"
case "$OUT/" in "$ROOT/"*) [[ "$OUT/" == "$ROOT/CLEAN_HOST_LOGS/"* ]] || { echo 'Output must be external or below CLEAN_HOST_LOGS'; exit 2; };; esac
rm -f "$OUT/host_build_and_audits.ok" "$OUT/HOST_PASS.txt"
run() { local n="$1"; shift; echo "== $n"; local rc=0; "$@" >"$OUT/$n.log" 2>&1 || rc=$?; tail -12 "$OUT/$n.log"; if (( rc != 0 )); then echo "STOP $n exit=$rc (resource failures are incomplete, not mathematical refutations)"; return "$rc"; fi; if grep -Ei '(^error:|declaration uses.*sorry|sorryAx)' "$OUT/$n.log" >/dev/null; then echo "FAIL diagnostics $n"; return 1; fi; }
run integrity python3 -B CLEAN_VERIFY.py
run migration python3 -B PHASE_II/CONSOLIDATION_R253/verify_R253.py
run versions bash -c 'lean --version && lake --version && python3 --version'
grep -F '4.35.0' "$OUT/versions.log" >/dev/null
run layers python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
run sector_build lake build R253_SectorStructure
run default_build lake build
run check lake check
run audits lake build Audit ReleaseAudit LocalStarAudit ResearchAudit
mapfile -t libs < <(python3 -c 'import tomllib; print("\n".join(x["name"] for x in tomllib.load(open("lakefile.toml","rb"))["lean_lib"]))')
[[ ${#libs[@]} -gt 0 ]]
run all_libraries lake build "${libs[@]}"
run sector_audit lake env lean Verification/Audit/ResearchAudit/SectorConsolidation.lean
grep -E 'R253 SECTOR FAIL-CLOSED PASS: 84 modules, [0-9]+ constants' "$OUT/sector_audit.log" >/dev/null
run exact_period python3 -B PHASE_II/RESEARCH_R250_PERIOD_CLASSIFICATION/R250_Exact.py
run exact_geometry python3 -B PHASE_II/RESEARCH_R251_GEOMETRIC_CLASSIFICATION/R251_ExactGeometry.py
run exact_support python3 -B PHASE_II/RESEARCH_R252_GENERAL_COMPLEX_SUPPORT/R252_Exact.py
run rev44 python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py
run environment_export lake env lean tools/export/ExportDeps_All.lean
grep -E '^FULL PROJECT AXIOMS PASS:' "$OUT/environment_export.log" >/dev/null
run export_coverage python3 -B tools/export/check_export.py "$OUT/environment_export.log"
printf 'PASS R253 BUILD AND AUDITS\n' > "$OUT/host_build_and_audits.ok"
run premise_prepare python3 -B tools/premise_index.py --prepare "$OUT/PremiseIndex.lean"
run premise_export lake env lean "$OUT/PremiseIndex.lean"
cp "$OUT/premise_export.log" "$OUT/premises.tsv"
run premise_registry python3 -B tools/premise_index.py --export "$OUT/premises.tsv" --host-confirmed --environment "$OUT/environment_export.log" --output "$OUT/RESEARCH_REGISTRY_HOST_CANDIDATE.json"
run graph_prepare python3 -B tools/fadenkarte/gen_lean.py "$ROOT" "$OUT"
run graph_export lake env lean -DmaxHeartbeats=0 "$OUT/DepGraph.lean"
run faden_binders lake env lean -DmaxHeartbeats=0 "$OUT/Klass.lean"
run refresh python3 -B PHASE_II/CONSOLIDATION_R253/prepare_host_refresh.py "$OUT"
run fadenkarte python3 -B tools/fadenkarte/fadenkarte.py "$OUT" "$OUT/RESEARCH_REGISTRY_REFRESH.json" "$OUT/FAEDEN_KONFIG_REFRESH.json" "$OUT/fadenkarte"
run final_integrity python3 -B CLEAN_VERIFY.py
printf 'PASS R253 full host build, audits and knowledge export; knowledge promotion pending review\n' | tee "$OUT/HOST_PASS.txt"
