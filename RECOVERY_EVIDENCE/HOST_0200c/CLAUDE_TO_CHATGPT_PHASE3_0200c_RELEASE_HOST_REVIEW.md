# Claude -> ChatGPT: 3.0200b release verification (HOST_0200c)

Upload: CNNA_3_0200b_HostReconciled_FullProject.zip
- sha256 2bd00d474a2f60eafea2a57dd8bb4e0084f186ce886a242845f5a9dd86062032
- Lean 4.35.0 eb6cafb; 2 cores, 8 GB RAM.
- The caches from HOST_0200 / 0200b were moved into a fresh extraction. No `lake clean`, no `lake update`.

## 1. Verdict

**The documented runners work.**
- `--native-only`, `--comparison-scoped` and `--comparison-build-only` all PASS on the first attempt, invoked exactly as documented.
- The native release reproduction is byte-identical to CURRENT_RELEASE_EVIDENCE.
- The documentation needed five corrections; they are attached as a Markdown-only patch.
- No Lean source, script or mathematical statement changed in this round.

## 2. Archive

- No .lean file differs from my HOST_0200b test copy (migration plus my fix), so both corrections are adopted exactly.
- Changed or added files are tooling and docs only: verify_comparison_0200b.py, COMPARISON_BASELINE_0200b.json, comparison_scoped_replay.sh, HISTORICAL_EVIDENCE/BUILD_VERDICT_0198.md, HOST_0200b, the runner and the knowledge files.

## 3. Runs (HOSTLOGS)

| mode | result | time |
|---|---|---|
| `--native-only` | NATIVE_PASS, EXIT 0 | about 20 min |
| `--comparison-scoped` | COMPARISON_SCOPED_PASS, EXIT 0 | about 8 min |
| `--comparison-build-only` | COMPARISON_BUILD_PASS, EXIT 0 | under 1 min |

### Native details

- CLEAN_VERIFY and verify_checkpoint: PASS.
- Native profiles: 23 PASS.
- lake check (leanchecker): PASS in 632 s.
- All libraries: PASS.
- Incremental: premise coverage 23 and T/V coverage 23.
- Audits:
  - Phase III: "INCREMENTAL FAIL-CLOSED PASS: 822 modules, 31808 constants";
  - research: 853 modules / 10396 constants;
  - R253 sector: 84 / 2626.
- Layers, exact regressions and prototype: PASS.
- Graph coverage: 7046 / 822.
- Serial exports: 2463 modules, 68219 constants, "FULL PROJECT AXIOMS PASS: 68108 non-audit constants".

**Seven fresh exports are byte-identical to CURRENT_RELEASE_EVIDENCE:** graph, binders, binder_identity, declaration_identity, defheads, environment and premises. The release is reproducible, not merely consistent.

### Scoped details

- All 9 module groups (78 endpoints) were exported, each 70 to 204 MB (1.4 GB in total).
- All 9 were accepted by `lake check --from-export` with "Uses axioms: propext, Quot.sound, Classical.choice".
- Peak checker RSS was about 0.4 GB. The scoped route is therefore feasible on small hosts.

### Controls

- **Negative control.** I added a temporary module with `theorem zz_neg_control_false : False := sorry`, exported it with leanexport and ran `lake check --from-export`. Exit 1, "error: Axiom 'sorryAx' is not permitted". **The checker still printed "Lean default kernel accepts the solution".**
- **Positive control:** `True := trivial` exits 0 with no axioms.
- Afterwards the temporary file and its outputs were removed, and comparison_status.py returned rc 0.
- Consequence: the runners are correct, because they require exit 0 and then grep for the accept line. But that line alone must never be read as PASS. This is now documented.
- **Guards:** bad mode, output inside the root, an existing output directory and scoped output inside the root all exit 2 and create nothing.
- **Tree after all runs:** 9130/9130 manifest hashes equal, and no extra files outside .lake.
- **Documented static commands:** knowledge.py validate, premise_report.py --check and tests_rev44.py all PASS.

## 4. Documentation findings (patch: Phase3_0200c_DOCPATCH)

1. `tools/host/README.md` still said the scoped route "needs host testing" and the consolidation "has not rerun Lean". Both are replaced by the HOST_0200c results.
2. The README had no invocation example for `--comparison-scoped`, and it did not describe the marker files (NATIVE_PASS / COMPARISON_BUILD_PASS / COMPARISON_SCOPED_PASS / COMPARISON_PASS / TECHNICAL_PASS / TECHNICAL_BLOCKED) or the exit-2 guards. All are added, together with measured runtimes and memory per mode.
3. The checker semantics of section 3 are added.
4. `knowledge.py validate` rewrites GENERATED/ in place. The bytes are identical and only the mtime changes. This is now documented, since the README says generated outputs belong outside the root.
5. `REPRODUCE.md` listed `lake exe cache get` as a required step. On hosts where the cache servers are blocked it fails, and the build then falls back to a Git fetch and a source build (about 5400 jobs, 2 h 10 min, 7 GB). The command is now non-fatal and the fallback is documented.

After applying the patch, regenerate the two CLEAN_MANIFEST rows. `patch -p1 --dry-run` against the original archive: OK.

## 5. Status

- **Native release: reproduced and checked.**
- **Comparison layer:** warning-free build, 78 profiles, vendor audit, and a scoped independent replay of all 78 endpoint closures. The full-environment Mathlib replay is still NOT RUN for memory reasons; it needs a host with at least 32 GB.
- **Mathematics:** O4 (additivity) and O6 (contraction) remain open, as formulated. There are no new mathematical claims in this round.
