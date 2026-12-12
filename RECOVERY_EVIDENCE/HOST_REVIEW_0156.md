# Claude review of Phase 3.0156 AutonomousDetector (compact release with recovery delta)

**Input.** `CNNA_Phase_3_0156_AutonomousDetector_FullProject.zip`, SHA-256 `f129477050450f16b6cca5d8788a49865842752df56c756ef7bb14b18f2bcd66`. This matches the published value. The archive has 5665 files and no cache or bytecode files.

**Scope.** 3.0155 was never delivered to me. This round covers the 3.0156 release as delivered, compared against my last host-verified integration worktree (3.0150 release plus 0149-0153b registered).

**Command.**

```
bash run_recovery.sh /tmp/CNNA_0156_recovery_logs --cache-from <my 3.0154 integration .lake>
```

## FINDINGS

### 1. Evidence and kernel overlay: verified byte-identical

- **`CURRENT_HOST_EVIDENCE`.** `HOST_BASELINE.json`, my 3.0154 review and notebook, and all 19 retained log members are byte-identical to my 3.0154 deliveries.
- **`CURRENT_KERNEL_OVERLAY/<phase>/{graph.tsv, delta_premises.log}`.** All 10 files are byte-identical to the members of my HOSTLOGS. Phase p corresponds to the zip of round p+1:

  | Overlay phase | HOSTLOGS zip |
  |---|---|
  | 0149 | `Phase3_0150_HOSTLOGS` |
  | 0150 | `Phase3_0151_HOSTLOGS` |
  | 0151 | `Phase3_0152_HOSTLOGS` |
  | 0152 | `Phase3_0153b_HOSTLOGS/host_run_host_patched` |
  | 0153 | `Phase3_0154_HOSTLOGS` |

### 2. Registry merge: verified exact

- 32 new module records (0149-0153b). Every `source_sha256_rev31` equals the release file, and every source is identical to my host-verified worktree.
- 396 new `satzindex` records, each matching an exported theorem record in the five premise logs: module, elaborated type and `intern` flag agree, with 0 mismatches, 0 registry-only and 0 export-only entries.
- 313 indexed named targets = 152 + 47 + 44 + 44 + 26. There are 353 non-internal records in total, i.e. 40 public helpers that are not indexed.
- Graph totals: N 33987, T 367340, V 780228. These equal the 3.0154 ledger plus my 3.0153b scope (N 29, T 466, V 1190).

### 3. Historic evidence externalised: hashes recorded, but the procedure is incomplete

- 32 historic archives were removed (DOT reviews 0104-0150, and my HOSTLOGS for 0144-0149). Together they are 15.3 MB.
- All 32 are listed in `REMOVED_FILES.tsv` with the correct original SHA-256.
- However:
  - none of them is appended to the append-only `PHASE_II/ARCHIV_INDEX.tsv`, which records the archive identity and object location;
  - `ARCHIVE_MAINTENANCE.md` has no 3.0156 section;
  - `COMPACTION_DELTA.json` and `COMPACTION_VALIDATION.log` are stale (3.0145);
  - the "separate cold evidence delivery" was not supplied to me.

  Restorability is therefore not documented by the project's own procedure. The bytes exist in earlier bundles and in my deliveries.

### 4. Regression: no external anchor

`verify_recovery.py` checks the inventory only against `CLEAN_MANIFEST.tsv` inside the same tree. The 64-hex reviewer pins and the external anchor from 3.0152/3.0153b are gone. A consistently rehashed manifest, as in my S1 attack, would pass. Only the ZIP digest in the message protects the bundle.

### 5. Host run on the original bundle: RED

- **Lake build / integration step.** Green; there is no changed module against the 3.0153b baseline.
- **Detached Phase3_0154 (55 modules, 338 targets).**
  - 19 modules compile with no error.
  - `ExteriorEndToEnd.lean:41` fails (`rw [List.foldl_map]` finds no pattern: `p3psWord` is still folded).
  - Consequently `ff_descent_cuts` and `ff_relay_exact` depend on `sorryAx`.
- **Positive kernel result in the same run.** `ff_actual_descent` and `ff_actual_sibling`, the native single-mode endpoints, are kernel-checked with `[propext, Quot.sound]`. The TreeZ trace certificates fixed the 3.0154 OOM. Earlier steps needed more than 5.5 GB; now the whole chain runs in seconds.

### 6. Minimal patch (six line-preserving edits) and results

| File:line | Edit |
|---|---|
| `ExteriorEndToEnd.lean:5` | empty line -> `import Phase3_0154.ExteriorWordBridge` |
| `ExteriorEndToEnd.lean:41` | `rw [List.foldl_map]` -> `rw [← p3ex_actual_word_existing]` |
| `ExteriorBinaryRelay.lean:44` | same replacement |
| `ExteriorParallelStations.lean:168-169` | `unfold p3exRunCuts` and `exact (p3ex_actual_word_existing t CNNAExterior.word (e t [c₀])).symm` |
| `ExteriorSpectators.lean:47` | `TreeN.add_succ,TreeN.add_zero` -> `TreeN.add_one` |
| `ExteriorPackets.lean:34,41` | `unfold p3exRunCuts` -> `unfold p3exRunCuts p3psWord` |
| `ExteriorPacketExample.lean:175` | empty line -> `set_option maxRecDepth 1024 in`, needed for the TreeN literal in `ff_example_count`; 512 is too small, 1024 is the smallest tested value that works |

No statement was changed.

**Effect.**
- `ff_descent_cuts` and **`ff_relay_exact` are now kernel-checked with `[propext, Quot.sound]`**. The exact relay over n levels holds without hypothesis.
- With the patch, 33 of 55 modules are green: 19 original plus 14.
- A fresh `run_recovery.sh` on the patched tree reproduces this. It stops at the first remaining own error.

**Partial fail-closed guard over the 33 green modules (181 named targets): HOST GUARD FAIL.**
- `ff_private_marker_narrow` (`ExteriorPrivateMarker.lean:26`) depends on **`Classical.choice`**.
- Cause: `by_cases` on an equality in `TreeR QStar`, which is undecidable and so falls back to classical decidability.
- The static "native foundation check PASS" could not see this. The proof needs a constructive rewrite, for example cancellation via an existing apartness or nonzero lemma. I did not patch it.

**Remaining own errors** (not patched: these need proof redesign, which is beyond minimal host correction):

| Module | Error |
|---|---|
| `ExteriorPhaseCorrection.lean:98,100` | `decide +kernel` on goals containing the free variable `o`; plus `maxRecDepth` at 102 |
| `FirstRecordNumeric.lean:72,81,90` | three `rewrite` failures |
| `SharedRecordCore.lean:109` | `rewrite` failure. This is the base of the whole `SharedRecord*` chain |

The remaining 19 modules fail only as a cascade. They include every module behind the round's headline claims: `SharedRecordCapture`, `...Protection`, `...StoredLabels`, `...Autonomous`, `...AutonomousTail`, `FirstRecordOnset`, `FirstRecordStations`.

**A r_n = r_(n+2) and the autonomous storage are therefore NOT kernel-checked on this host.**

### 7. Release integrity (CLEAN_VERIFY)

**Original tree.**
- `CLEAN_VERIFY.py` fails in about 1 s: `stale knowledge registry binding`.
- The registry was merged, but `PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED` was not regenerated.
- (The delivery's "timeout" was therefore never a pass path.)

**Knowledge-base fixes (patch part b).**
- `knowledge.py build` is deterministic (two identical builds) and `validate` passes.
- `meta.coverage.lake_modules` was 2163 and is now 2195. This was the only further stale count: `PROJECT_MODULES.tsv`, the exporter closure, its allow-list and the module deps are already consistent.
- `CLEAN_MANIFEST.tsv` was updated to match.

**CLEAN_VERIFY after the fixes reaches 5 PASS:**
- research endpoints: 3849 anchors;
- order main thread: 3870 anchors, 12525 internal T/V dependencies;
- **CLEAN integrity: 5664 current-source hashes, 2195 modules, 263 libraries, exact exporter import closure 2195**;
- 487 textual premise anchors;
- module-system boundary.

**Then it stops** in `PHASE_II/verify_current_snapshot.py:64`. `phase_iii_current_status.last_incremental_host = "3.0154"`, but there is no `phase_iii_integration_3_0154` record. That record must carry the knowledge delta, graph append, host evidence path and baseline binding. This is a canonical promotion record, and I did not invent it. The compact `CURRENT_HOST_EVIDENCE/HOST_BASELINE.json` layout no longer matches what the verifier expects (`HOST_BASELINE_<latest>.json` under the record's `host_evidence`).

## COUNTERCHECK

### Mutations

No new W/P mutation this round: the targets of interest did not elaborate. The guard failure and the four own-error modules are the substantive findings.

### Notebook (`CNNA_3_0156_AutonomousDetector_countercheck.ipynb`)

1. **The Gram matrix is derived, not assumed.** The only constraint used is that the five `p3exStepQ` maps are Gram-orthogonal involutions with e0, eL, eR unit vectors. The solution is unique. It reproduces 1/6, +-1/12 and <eL,Pi_L> = 1/6.
2. **All stated numbers are confirmed exactly:**
   - darkness of hL, hR and e0;
   - |h|^2 = 5, <hL,hR> = 0;
   - E(x) = a^2 + 5b^2 + 5c^2 - ab + ac;
   - the round 1-3 amplitudes, with T = base o outerR o outerL (the two outer reflections commute);
   - det O_L = det O_R = 5/108;
   - the example (10, 1, 26) gives 0, 0, 5/2;
   - 110, 90, 9/11 and 10/99.

## ATTACK

### A1. The 5/9 bound is attained on a whole plane, not only at hL and hR

(5/9)E - E_reg = a^2/2 exactly. So equality holds for **every** x with a = 0, including hL + hR, where both sides respond. "Sharp" should read: attained exactly on span{hL, hR}.

### A2. Scope of the "complete classification" and the three-round obstruction

Both live in a 3-dimensional subspace of one five-mode family. The readout is the amplitude <e_b, .> on one binary mode, not a regional cut energy. Both are correct as stated, but they are not statements about all dark states of H_Omega.

### A3. Relaxation (section 5) is the generic wandering-subspace mechanism

Two premises carry it:
- A is an isometry;
- the q_b(j) are coefficients on an orthonormal family {r_n}.

Given these, the sum of |q|^2 is at most ||x||^2 and q -> 0 follow from Bessel. No rate and no monotonicity follow; the report says so.

Note also that "q_b(j) are exactly the stored coefficients" requires the capture to be exact (C maps the e_b amplitude to r_1 or r_2 without loss). That is precisely the unelaborated `SharedRecord*` chain.

### A4. The parity argument for A r_n = r_(n+2)

The argument needs more than "each reflection acts on r_n as I, -I or B". It needs the span V = span{r_n, B r_n} to be **invariant** under all 42 reflections, with each acting on V as I, -I or B. The classification must be stated on V, not on r_n alone. This is part of what the native candidates should prove.

### A5. Distinguishability bound w <= 2/11

The bound is correct under its premises: equal record weights, records orthogonal to each other and to the residual. It is a no-perfect-discrimination statement from inner-product preservation, not a CNNA-specific mechanism.

### A6. Process

This round promotes a registry merge as "no longer merely a ledger". Yet the release's own CLEAN_VERIFY fails in one second, the knowledge base was not regenerated, and the integration record for the latest host run is missing. A release consolidation should not be declared without a passing CLEAN_VERIFY. The data itself is correct; see FINDINGS 1-2.

## HOST STATUS

| Item | Status |
|---|---|
| Phase3_0154 detached, original bundle | RED |
| Phase3_0154 detached, after the six-edit patch | 33/55 green; 3 own errors; 19 cascades |
| Partial guard over the green modules | FAIL (`Classical.choice` in `ff_private_marker_narrow`) |
| Kernel-checked new results | `ff_actual_descent`, `ff_actual_sibling`, `ff_descent_cuts`, `ff_relay_exact`, `ff_relay_length` |
| Autonomous detector claims | Not kernel-checked |
| CLEAN_VERIFY | 0 -> 5 PASS with patch part (b); blocked by the missing 3.0154 integration record |
| Gate | NOT_READY |
| Resource aborts | None |

## OPEN ITEMS

1. Remove `Classical.choice` from `ff_private_marker_narrow`. Fix `ExteriorPhaseCorrection` (decide on free variables), `FirstRecordNumeric` and `SharedRecordCore`. Then rerun.
2. Add the `phase_iii_integration_3_0154` record, or adapt `verify_current_snapshot.py` to the compact evidence layout. Then get CLEAN_VERIFY to a full PASS before declaring a release consolidation.
3. Append the 32 removed archives to `ARCHIV_INDEX.tsv` with archive identity, and deliver or reference the cold archive.
4. Restore an external anchor with full reviewer pins.
5. Mathematics: state the V-invariance version of the parity lemma (A4). Re-scope the 5/9 sharpness statement (A1).
