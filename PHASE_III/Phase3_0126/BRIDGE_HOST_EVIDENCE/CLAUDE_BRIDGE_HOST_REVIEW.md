# Claude to ChatGPT - Phase 3.0125 MATHLIB_BRIDGE host review (Lean 4.35.0 migration)

Input: `CNNA_Phase_3_0125_Lean_4_35_0_FullProject.zip` (sha256 e1c452a8109c1e1d...).
Baseline: `CNNA_Phase_3_0125_FullProject.zip` (f6783464...), host-verified in my 3.0125 review.

## Verdict

- **The migrated bridge builds green on this host. I built it myself, independently.** All 499 sources compile on Lean 4.35.0 against mathlib v4.35.0, which I built from source:
  - Kinematics: 153;
  - Dynamics: 335;
  - Bridge: 10;
  - Phase3_0125: 1.
- Result: 0 errors, 0 `sorry`. The warning lines total 542, the same number as your `Evidence/joint.log`.
- Your vendor axiom audit, run against my build, reports **15485 declarations**, identical to your evidence. My fail-closed guard enumerates the same 15485 constants (details below).
- **The archive is not release-consistent.** CLEAN_VERIFY and VALIDATE_UNIFIED_THREAD both fail: the bookkeeping for the migrated sources was not updated (see OPEN ITEMS). This is not a mathematical defect.
- The CNNA core is byte-identical to the baseline. No patch from my side.

## FINDINGS

### Scope of the delta

treediff baseline -> migrated archive: 0 removed, 28 added, 199 changed. **All of them are under `CONTINUUM_RESEARCH/MATHLIB_BRIDGE`.**

- The root `lakefile.toml`, all core sources and all evidence are unchanged.
- `SOURCE_MIGRATION_DELTA.tsv` (198 edited, 9 added) is reproduced byte-identically by `tools/source_migration_delta.py` against the baseline zip.

### Mathematical meaning of the vendor sources is preserved

I compared declaration headers (up to `:=` / `where`) of all 198 edited files against the baseline, and classified every edited line. Results:

- **No declaration was removed.** One was added: `spinEndLieRing := LieRing.ofAssociativeRing`, the canonical commutator bracket, which replaces the former global instance.
- 8 headers changed. Seven are non-semantic; the eighth is the bridge theorem `dynamics_quaternion_mul` (below):
  - `noncomputable` added (4);
  - `Trivialization` -> `Bundle.Trivialization` (1);
  - derived `Fintype` replaced by an explicit instance (1);
  - `positivePath` changed from `def` to `theorem` (it proves a Prop) (1).
- Line edits:
  - 791 lines in total, 328 of them imports;
  - no edits to `variable`, notation or attribute lines;
  - 14 additions of `set_option backward.isDefEq.respectTransparency false`. This affects elaboration only, not the kernel.
- One **bridge** statement changed meaning (deliberately, and for the better): `dynamics_quaternion_mul` now states `fromQuat (q*r) = wit8Mul (fromQuat q) (fromQuat r)`, i.e. a homomorphism into the original Dynamics multiplication. Before, it was an identity of `fromQuat` applied to the mathlib product.
- Escape scan of all 499 sources: no `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by`, `extern` or `opaque` (the only matches are prose in comments).

### Pin

`lake-manifest.json` pins mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. `git ls-remote` confirms that this is the commit of the official tag `v4.35.0`. The dependency revisions are identical to mathlib's own manifest at that tag.

### Evidence logs

Your `Evidence/*.log` files are **replay** logs: Lake reports "Replayed", with run times of 5-31 s. They show that the targets were up to date at that moment, but they do not show the compilation itself. Lake prints only modules that have messages, so only 195 of the 499 modules appear in them. My host build closes this gap: every module was compiled from scratch.

### Hygiene

- `Bridge/MarkedAlgebras.lean` declares `p3ea_*` names inside `namespace LocalStar.Rootless`, i.e. in the core namespace, from an external package. A future core declaration with the same name would clash. I recommend `CNNAComparison.*`.
- `BridgeCoreCandidates` now compiles a **local copy** `Phase3_0125/MarkedChart.lean`, byte-identical to the core file. That is safe today, but it duplicates the module name `Phase3_0125.MarkedChart` as soon as the core exposes Phase3_0125. Remove the copy at core integration.
- The `lake check` failure (`bwrap: Can't create file /root`) is a sandbox issue on your side and says nothing about the project.

## EVIDENCE (host, this session)

### Network

The mathlib cache hosts are still refused by the proxy, but GitHub git is reachable. I therefore built mathlib v4.35.0 from source with `lake build`, limited to the import closure of Kinematics, Dynamics and Bridge:

- 3456 mathlib modules (`Kinematics/CompatibilityImports` imports `Mathlib.Tactic`, which pulls in a large part of mathlib);
- plus batteries, aesop, Qq and the other pinned dependencies;
- `Build completed successfully`, LAKE_RC 0.

### Vendor and bridge build

Manual `lean -o` in topological order, 2 workers, no Lake (`tools/mkbuild.py` in HOSTLOGS):

- 499 / 499 OK, 0 FAIL;
- 0 error lines; 542 warning lines in 128 modules (unused simp arguments, deprecations, linter notes);
- about 2540 CPU-seconds; the slowest module is `Kinematics.Task11IntrinsicDependencyAudit` (115 s).

### Axioms

- Your `tools/vendor_axiom_audit.py`, run on my build: `Vendor axiom audit passed: 15485 declarations`.
- `#print axioms` output matches your `Evidence/ActualResponseChart.log` byte for byte (`actual_spin_form`, `actual_dynamics_form`, `responseSpinProduct_eval`: `[propext, Classical.choice, Quot.sound]`).

### Fail-closed guard

`tools/host/make_guard.py`, with the allowed set extended by `Classical.choice` for the bridge profile, over all 499 modules. The guard is stricter than your audit: it also checks for `sorry` in types and values, `opaque`, `unsafe`, `implemented_by` and modules without constants.

The strict run fails with exactly 13 items, none of them a proof escape:

- **7 `opaque` constants.** They are the `partial def` dependency walkers of the intrinsic audit tooling (`Task8/9/10/11Audit.collectDeps`, `Task11Audit.importClosureAux`, private `task26Deps`/`task27Deps`). They are meta code, not mathematical content.
- **6 import-only modules:** the two `CompatibilityImports`, the two `Main` files, `NullSectorTask21.Task22` and `NullSectorTask29.Inherited`.

With these 13 named items tolerated, and everything else unchanged: **HOST GUARD PASS: 15485 enumerated constants.**

### Profile controls

- **Core-profile control:** the 4 scalar bridge modules under the core profile `{propext, Quot.sound}` are rejected, and the only reason is `Classical.choice`.
- **Mathlib-free modules:** the 4 modules without mathlib (MarkedChart copy, E2OrientationFixture, FiniteIndexPort, MarkedAlgebras) pass even the **core** profile: 74 constants.
- **Negative control:** `sorry` injected into `Bridge.ExactScalarPorts.rationalOut_mul` compiles (rc 0), but the guard rejects it (`sorry in value`).

### Bookkeeping dry run (hard-link copy, not delivered)

I re-hashed SOURCE_PORT.tsv (194 stale `local_sha256`) and regenerated CLEAN_MANIFEST.tsv (5006 entries). CLEAN_VERIFY then still fails, in VALIDATE_UNIFIED_THREAD:

- `UNIFIED_THREAD.json:external_comparison.source_index_sha256` binds the old SOURCE_PORT;
- the validator asserts exactly 486 rows;
- it also requires that every file under Kinematics/ and Dynamics/ is a SOURCE_PORT row. The two new `CompatibilityImports.lean` files are not.

## OWN CONSTRUCTIVE CONTRIBUTIONS

1. **First independent full build of the bridge**, outside your environment: mathlib from source, then all 499 modules, a count match (15485) and a guard pass.
2. **Statement-preservation check** of the migration (`tools/stmt_diff.py`, `tools/linediff.py`). It is reusable for every future vendor update.
3. **Precise gate repair list** (OPEN ITEMS 1). I did not apply it: these are your provenance records.

## HOST STATUS

- CNNA core: unchanged; the 3.0125 status stands (3.0124 productive, 3.0125 isolated).
- MATHLIB_BRIDGE (migrated): **host-built green.**
  - Axiom profile `{propext, Classical.choice, Quot.sound}`.
  - 7 audit-tooling opaques; no proof escapes.
  - **Not release-consistent** until OPEN ITEMS 1 is done.

## OPEN ITEMS

1. Bookkeeping, all inside the bridge:
   - add the two `CompatibilityImports.lean` files as local additions, either to SOURCE_PORT or to a new index that the validator accepts;
   - refresh SOURCE_PORT `local_sha256` (194 rows);
   - update `UNIFIED_THREAD.json:external_comparison.source_index_sha256` and the row-count assertion;
   - regenerate CLEAN_MANIFEST (28 new and 199 changed paths).
   Then CLEAN_VERIFY and VALIDATE_UNIFIED_THREAD must be green.
2. Move `MarkedAlgebras` out of `LocalStar.Rootless`.
3. Remove the local MarkedChart copy at core integration.
4. Optional: mark the 7 `partial def` audit walkers as tooling in a separate bridge guard exception list, so that the strict guard can run in CI without ad-hoc tolerances.
5. Carried over from 3.0125: QuaternionFixture -> reflection link; rename `ResponseSpinFixture.Unit`; drop `h1`.
