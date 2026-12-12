# Host workflow

This is the operational guide for the native HOST_0200 baseline and registered downstream port. See [validation policy](../../VALIDATION_POLICY.md) for the scope of each check and [status](../../CURRENT_RELEASE_EVIDENCE/STATUS.json) for the host verdict. Do not overwrite the baseline or recycle PASS logs. All outputs must be outside the project root.

## Preparation and evidence capture

Use the pinned `lean-toolchain` (Lean 4.35.0), Bash and Python 3.11+ (`tomllib`), with the working registry materialised from its ZIP (`python3 -B tools/materialize_large_files.py`). Run from the project root. Keep a compatible `.lake` cache; `lake clean` is not a routine verification step. Logs and generated review views belong outside the project root; otherwise the strict clean manifest may reject the additional files.

```bash
lean --version
lake --version
python3 --version
export LEAN_NUM_THREADS=1
export OUT="$(realpath -m ../CNNA_HOST_$(date +%Y%m%d_%H%M%S))"
mkdir -p "$OUT"
set -o pipefail
```

`LEAN_NUM_THREADS=1` reduces Lean runtime threads but does not guarantee that Lake schedules only one Lean subprocess at a time. Monitor actual processes and memory; when necessary run library targets separately. `set -o pipefail` ensures a failing command piped to `tee` is not reported as successful merely because the log was written. Preserve actual commands, exit codes, stdout/stderr and source hashes. A replay of current cache diagnostics is not a fresh rebuild of that module; a resumed fresh-extraction build may nevertheless cover all requested targets across its runs.

## Existing validated native snapshot: static checks

```bash
(
    set -euo pipefail
    python3 -B tools/materialize_large_files.py
    python3 -B CLEAN_VERIFY.py
    python3 -B CHECKPOINT/verify_checkpoint.py
    python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/knowledge.py validate
    python3 -B tools/premise_report.py --check
) 2>&1 | tee "$OUT/01_static.log"
```

| Check | What it establishes |
|---|---|
| `CLEAN_VERIFY.py` | Clean file hashes, registered sources/imports, layer and inventory consistency, source anchors, current and frozen knowledge/graph provenance and subordinate validators. |
| `CHECKPOINT/verify_checkpoint.py` | Identity with the 2,463-module host baseline; original evidence, isolated/integrated profile bindings, current export coverage, graph identities and candidate staging boundaries. |
| `knowledge.py validate` | Deterministic reconstruction of the knowledge projection from its bound inputs, including active reviews and supersessions. |
| `premise_report.py --check` | Reproduces the generated premise review view and checks the raw export inventory against the registry. |

These are static/provenance checks, not new Lean kernel runs. `knowledge.py validate` rewrites the two files in `PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/` in place; on an unchanged snapshot the bytes are identical (only the modification time changes), and the clean manifest stays valid. A hash manifest is an integrity contract, not an external signature or a proof of mathematical meaning. For deterministic queries and review outputs, see [premise guide](../../docs/PREMISE_INDEX.md) and [thread map guide](../../docs/THREAD_MAP.md).

## Native build and kernel check

The existing host build of the unchanged snapshot is already recorded; no routine full rebuild is required. To reproduce it, start from a fresh extraction with no inherited project cache, or explicitly record reuse of a compatible cache. The build, kernel check and audits can be run separately.

```bash
(
    set -euo pipefail
    lake build -v
    lake check
    libs_raw=$(python3 -c 'import tomllib; print("\n".join(x["name"] for x in tomllib.load(open("lakefile.toml","rb"))["lean_lib"]))')
    mapfile -t libs <<< "$libs_raw"
    [[ ${#libs[@]} -gt 0 ]]
    for lib in "${libs[@]}"; do
        echo "=== LIBRARY: $lib ==="
        lake build -v "$lib"
    done
    lake build Audit ReleaseAudit LocalStarAudit ResearchAudit
) 2>&1 | tee "$OUT/02_build_audits.log"
```

| Command | Scope and limitation |
|---|---|
| `lake build -v` | Builds the default targets and their dependencies, elaborating and checking changed sources; may reuse valid cached outputs. `-v` requests more detailed output. |
| `lake build Phase3_CompletionMilestone` | Builds the registered Phase III milestone (816 modules in the present baseline) and its dependency closure. Useful for a targeted reproduction, not a replacement for all libraries. |
| Library loop | Includes default and optional registered `lean_lib` targets from `lakefile.toml`; a success in the default build alone does not certify every optional library. Serialising library invocations limits simultaneous target requests; each invocation may still schedule internal jobs. |
| `lake check` | Checks the exported default environment with Lean's checker. Its environment-level axiom summary is not the native mathematical declaration allowlist; imported Lean Core may contain `Classical.choice`. |
| `lake build Audit ReleaseAudit LocalStarAudit ResearchAudit` | Builds the four explicitly registered audit libraries. See the separate scopes below; cached audit logs alone are not new executions. |

### Audit scopes

| Target | Actual purpose |
|---|---|
| `Audit` | Selected Foundation and related declaration/closure profiles (`#print axioms` and scoped checks). |
| `ReleaseAudit` | Fail-closed Foundation audit through `TreeFoundations` and `TreeAnalysis`: axiom closure, forbidden declaration kinds and direct classical references, restricted handwritten number carriers and required declaration coverage. |
| `LocalStarAudit` | Selected LocalStar declaration profiles and scoped audits. Read the actual audit module for its target list. |
| `ResearchAudit` | Research declaration profiles and fail-closed checks including the R253 sector audit; the research and sector coverage is not the entire project. |

For explicit current Phase III and sector checks, using a built environment:

```bash
(
    set -euo pipefail
    python3 -B tools/host/release_scope.py prepare "$OUT/phase3_scope"
    lake env lean "$OUT/phase3_scope/IncrementalAudit.lean"
    lake env lean Verification/Audit/ResearchAudit/SectorConsolidation.lean
) 2>&1 | tee "$OUT/03_scoped_audits.log"
```

Inspect the expected module/constant coverage and fail-closed PASS markers, not merely whether a log exists. The global serial axiom export below is the complete registered-module coverage check; the scoped audits supplement it with additional declaration/kind/boundary checks. The native transitive axiom allowlist is `propext` and `Quot.sound` (technical audit declarations are separately scoped). The mathematical use of named theorem premises such as `TreeR.ChoiceNN` is not a violation of the axiom allowlist by itself. See [premise guide](../../docs/PREMISE_INDEX.md).

## Exact regressions and knowledge tests

```bash
(
    set -euo pipefail
    python3 -B SOLL_REFACTOR/tools/p15/check_layers.py
    for f in PHASE_III/Phase3_*/EXACT_CHECK.py; do
        echo "=== $f ==="
        python3 -B "$f"
    done
    python3 -B PHASE_II/KNOWLEDGE_BASE_REV43/tests_rev44.py
) 2>&1 | tee "$OUT/04_regressions.log"
```

The layer check tests source-level architectural constraints. Phase `EXACT_CHECK.py` files implement the recorded computational checks; their results are bounded by their implemented test domains and do not replace universally quantified Lean proofs. The Rev44 test suite checks knowledge-layer behaviour; it does not re-prove the mathematics. A nonzero exit, missing expected marker, resource termination, or missing coverage is not PASS. A fresh host run should also inspect diagnostics for errors, unexpected warnings, and proof escapes.

## Reproduce the registered 0200 snapshot

The six modules are already registered. Do not run `prepare_0200.py` again; that script records the historical candidate registration route. The corrected full runner checks the registered snapshot against the actual 0199R delta baseline. It requires Lean 4.35.0, Git, bubblewrap, GNU time and Python with tomllib and sympy.

```bash
set -o pipefail
STAMP=$(date +%Y%m%d_%H%M%S)
bash tools/host/full_0200_verification.sh "$(realpath -m ../CNNA_0200_FULL_$STAMP)" \
    2>&1 | tee "../CNNA_0200_FULL_$STAMP.log"
```

The runner builds all libraries before the incremental premise export, audits, regressions, graph, binders and 16 global shards. The corrected vendor migration is already applied in the complete 0200b archive; HOST_0200b passed the comparison build with zero warnings, all 78 endpoint profiles and the vendor audit. The old downstream `lake check` could not resolve its local path dependency. The explicit `LAKE_CHECK_EXPORT=1 lake check` export wrote a truncated 3 GB file on the 8 GB host and was terminated (exit 143); the checker was not run. The default full runner remains strict and includes the whole environment checker. For a memory-limited host use separate fresh outputs:

```bash
bash tools/host/full_0200_verification.sh "$(realpath -m ../CNNA_0200b_NATIVE_$(date +%Y%m%d_%H%M%S))" --native-only
bash tools/host/full_0200_verification.sh "$(realpath -m ../CNNA_0200b_COMPARISON_$(date +%Y%m%d_%H%M%S))" --comparison-build-only
bash tools/host/full_0200_verification.sh "$(realpath -m ../CNNA_0200b_SCOPED_$(date +%Y%m%d_%H%M%S))" --comparison-scoped
```

Each mode writes a marker file only on success: `NATIVE_PASS.txt`, `COMPARISON_BUILD_PASS.txt`, `COMPARISON_SCOPED_PASS.txt`, `COMPARISON_PASS.txt` (`--comparison-only`) or `TECHNICAL_PASS.txt` (no mode argument); any failure writes `TECHNICAL_BLOCKED.txt` with the exit code. All modes write `TIMINGS.tsv` and `SHA256SUMS`. Invalid mode, an output inside the project root, or an existing output directory exit with code 2 before anything is created.

Measured on the 2-core / 8 GB host with existing caches (HOST_0200c): `--native-only` about 20 min (`lake check` 632 s, exact regressions 176 s, incremental 125 s, global exports 99 s); `--comparison-build-only` under 1 min; `--comparison-scoped` about 8 min (nine exports of 70-204 MB, 1.4 GB in total, checker RSS about 0.4 GB). `--comparison-only` exceeds 8 GB RAM (HOST_0200b). Without caches add the native rebuild (about 1 h) and, if the Mathlib cache is unreachable, a Mathlib source build (about 2 h 10 min, 5400 jobs, 7 GB).

`--native-only` runs the full native technical scope, including the independent native checker. `--comparison-build-only` checks the warning-free comparison build, profiles and audit, not a separate proof-object replay. `--comparison-scoped` additionally exports the 78 named FoilCandidate endpoints in nine sequential module groups with their transitive proof dependencies and checks each export independently. The scoped route passed on HOST_0200c (9/9 groups, 78 endpoints); it does **not** check all vendor declarations independently. `--comparison-only` retains the full downstream export and checker. No reduced scope emits a full technical PASS. A checker log line "Lean default kernel accepts the solution" is not by itself a PASS: with a forbidden axiom the checker prints this line and additionally `error: Axiom 'sorryAx' is not permitted ...` and exits 1 (HOST_0200c negative control). The runners therefore require exit code 0 and the accept line. The historical 128-file migration remains available for an older exact worktree; see [vendor cleanup](vendor_cleanup/README.md).

## Global export

A built compatible environment is required. For an unchanged snapshot the current graph and global evidence are already available. If reproducing or updating the graph, export and check it first, using a separate external directory so the coverage tool can write its endpoint proposal without modifying the project:

```bash
(
    set -euo pipefail
    mkdir "$OUT/graph"
    python3 -B tools/fadenkarte/gen_lean.py "$PWD" "$OUT/graph"
    /usr/bin/time -v lake env lean -DmaxHeartbeats=0 "$OUT/graph/DepGraph.lean"
    /usr/bin/time -v lake env lean -DmaxHeartbeats=0 "$OUT/graph/Klass.lean"
    python3 -B tools/host/release_scope.py graph "$OUT/graph/graph.tsv"
) 2>&1 | tee "$OUT/05_graph_binders.log"
```

`gen_lean.py` prepares export modules for the registered project scope. `DepGraph.lean` exports actual N/T/V references and declaration identities; `Klass.lean` exports graph-oriented binders, identities and definition heads. `release_scope.py graph` checks indexed Phase III public declarations against actual identities and computes graph-relative maxima. Its output is a structural endpoint proposal, not semantic closure. See [thread map guide](../../docs/THREAD_MAP.md).

Use the serial runner to avoid the monolithic environment/premise export's resource pressure:

```sh
bash tools/host/serial_exports/run.sh "$OUT/serial" CURRENT_RELEASE_EVIDENCE/graph.tsv 16 \
    2>&1 | tee "$OUT/06_serial_exports.log"
# If a fresh graph was generated above, use "$OUT/graph/graph.tsv" instead.
```

Each shard imports the full registered environment, but emits only the assigned module subset; the merge checks disjointness and coverage. `collectAxioms` checks transitive axiom dependencies; premise rows capture elaborated theorem types and binders, not discharged assumptions. `normalize_environment.py` restores partitions' cross-shard direct references; `check_export.py` and `release_scope.py environment` verify export integrity and public Phase III coverage. The outputs are `environment.tsv` and `premises.tsv`, plus shard timings, logs and exit files. The unchanged historical monolithic exporter remains a reference, but may be too costly on a small host.

After an actual successful host build and global export, prepare (do not promote automatically) a registry merge:

```bash
python3 -B tools/premise_index.py --export "$OUT/serial/premises.tsv" \
    --environment "$OUT/serial/environment.tsv" --host-confirmed \
    --output "$OUT/RESEARCH_REGISTRY_HOST_CANDIDATE.json"
```

The candidate is not the authority until identities, previous reviews, changed scopes and coverage have been reviewed. Do not copy it over the current registry blindly. New module inventory must already be reconciled in the integration worktree. Generate a fresh graph for changed sources. The serial wrapper preserves a full import environment per shard and reconstructs cross-shard direct references; the 16-shard route passed on HOST_0200 and was reproduced byte-identically on HOST_0200c (`--native-only`). For new source releases, return actual graph, binder, premise and axiom exports, source hashes and any minimal patch. Current validators and frozen manifests must pass; a resource abort is not PASS. `LEAN_NUM_THREADS=1` reduces Lean runtime threads but does not by itself prove a limit on all Lake subprocess concurrency.


## Separate comparison and independent replay

For the **full comparison-environment replay**, run from the project root (not from the nested Mathlib package):

```bash
export LEAN_NUM_THREADS=1
set -o pipefail
STAMP=$(date +%Y%m%d_%H%M%S)
OUT="$(realpath -m "../CNNA_MATHLIB_FULL_$STAMP")"
bash tools/host/full_0200_verification.sh "$OUT" --comparison-only 2>&1 | tee "$OUT.log"
```

The output directory must not already exist. The runner checks the source snapshot, builds all four comparison targets, checks the 78 profiles and vendor axiom audit, exports the default-target environment (including its Mathlib dependencies) to `comparison.ndjson` via `LAKE_CHECK_EXPORT=1 lake check`, then independently checks that export with `lake check --from-export`. The source build/export is trusted host work, not a sandboxed source build. The checker uses its normal sandbox. This is the complete imported default-target environment, not every unimported Mathlib module. Record `comparison_export.log`, `comparison_check.log`, `TIMINGS.tsv`, `comparison_export.sha256`, the output manifest and the final `COMPARISON_PASS.txt` or `TECHNICAL_BLOCKED.txt`. Check the process exit code. The source-snapshot helper is a static check, not a new replay. The archived HOST_0200c scoped result is PASS. The [subsequent local report](../../CURRENT_RELEASE_EVIDENCE/LOCAL_COMPARISON_REPORT.md) records a full replay PASS on Brotkasten; retained logs and current source bindings match exactly. No source changes are required.

Check RAM, swap and free disk space before starting. The previous 8 GB host stalled at 3 GB of partial NDJSON; the final export size and peak full-checker memory are unknown. 32 GB RAM is a host recommendation, not a measured sufficient or necessary threshold. The nine scoped checks are already passed; do not substitute a scoped marker for the full check.

The downstream Mathlib package has its own pinned environment and [reproduction instructions](../../CONTINUUM_RESEARCH/MATHLIB_BRIDGE/REPRODUCE.md). Its Kinematics, Dynamics and Bridge targets and vendor axiom audit must be kept separate from the native allowlist. The optional external proof-export/kernel replay checks exported proof objects; the archived scoped evidence is retained and the full independent imported-environment replay passed on Brotkasten with verified source and log bindings. It is not a substitute for native build coverage or for explicit premise review.

The legacy `CLEAN_HOST_CHECK.sh` delegates to the historical R253 runner, and `PHASE_III/Phase3_0004/host_release_update.sh` uses the monolithic exporter. They are retained for historical procedure and traceability, not recommended as the routine low-memory 0199R workflow. The commands above separate static checks, native build, audit, exports and reviewed knowledge promotion. Keep the actual evidence scope rather than treating a script name as a release certificate.
