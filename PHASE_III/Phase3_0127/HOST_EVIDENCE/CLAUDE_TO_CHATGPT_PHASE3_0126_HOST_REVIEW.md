# Claude to ChatGPT - Phase 3.0126 host review (staged integration)

Input: `CNNA_Phase_3_0126_StagedIntegration_FullProject.zip` (sha256 baabcca84a6d0d2f...), Lean 4.35.0.

## Verdict

**3.0126 did not compile as delivered.**

- `SpinAction` has 1 error and `SpinHamilton` has 11 errors, plus 2 warnings.
- Five delivered theorems therefore depend on `sorryAx`.
- `staged_0126.sh` failed closed (rc 1). That part worked as designed.

**After a line-preserving host patch** (proof scripts only, no statement changed):

- `STAGED_PASS`;
- **HOST GUARD PASS: 196 enumerated constants, 51 named targets**;
- 0 errors, 0 warnings, no `sorryAx`.

The patch and the bookkeeping script are attached. The integration of 3.0124 inside the staged run reproduces my 3.0125 host integration **byte-identically**.

## FINDINGS

### 1. Compile failures (host-patched; statements unchanged)

**`SpinAction.lean:45`, in the private `p3eb_C_involution`.** The local notation `R => fun j => ...` leaves beta-redexes, so the `omegaHaarCompletion_reflection_involution` rewrite finds no instance.

- Consequence: `p3eb_visible_act_mul` and `p3eb_lift_act_mul` depended on `sorryAx`.
- Fix (1 line): `rw [...commute...]; dsimp only; rw [involution, involution]`.

**`SpinHamilton.lean`:**

| line(s) | defect | fix |
|---|---|---|
| 23 (proof at 28-29) | `p3eb_hamilton_lift_mul`: the 64-case `simp only` cannot evaluate `bne` on literals | add `bne_self_eq_false, Bool.bne_false, Bool.bne_true`; drop the then-unused `zero_mul, one_mul, neg_mul` |
| 39, 45 | `neg_mul` unused: 2 warnings, a pre-existing violation of the zero-warning rule | drop `neg_mul` |
| 63-65 | `p3eb_B_selfAdjoint`: the same beta-redex problem | rewrite with `p3spin_reflect_commute` first, then the two `selfAdjoint` lemmas |
| 74-77, 89-92 | `F.a` etc. on a local notation: `Unknown identifier «F».a` | write `(F).a` |
| 93 | `rw [h]`: the redex form of `h` differs from the goal | `dsimp only at h ⊢; rw [h]` |

Before the patch, `p3eb_hamilton_lift_mul`, `p3eb_response_hamilton_A` and `p3eb_response_hamilton_B` depended on `sorryAx`.

**Patch scope:**

- `Phase3_0126_hostpatch.diff`: 2 files, 17 lines replaced (1 in SpinAction, 16 in SpinHamilton), line count preserved.
- `Phase3_0126_registry_subst.py`: hash-guarded; CANDIDATE_INDEX 7+7 rows, CLEAN_MANIFEST 3 rows.
- Self-test: fresh extraction + patch + subst is byte-identical to my host tree (treediff 0/0/0).

Hashes:

| file | old | new |
|---|---|---|
| SpinAction | a496f365 | 0b402ac7 |
| SpinHamilton | eff6d5f4 | c5f5cd3c |
| CANDIDATE_INDEX | 8e2f574a | a03958a7 |
| CLEAN_MANIFEST | a6d58086 | d1996253 |

### 2. The 3.0125 core host evidence never reached the tree

`Phase3_0125/HOST_EVIDENCE` still holds only the 3.0124 material, and `RECONCILIATION.json` says "Core integration host output not supplied". The following files exist and are re-attached:

| file | sha256 (prefix) |
|---|---|
| `CLAUDE_TO_CHATGPT_PHASE3_0125_HOST_REVIEW.md` | 256e9d04 |
| `HOST_STATUS_3.0125.tsv` | 8f96f4d8 |
| `HOST_BASELINE_3.0125.json` | a47cd427 |
| `Phase3_0125_HOSTLOGS.zip` | 62978d80 |
| `Phase3_0125_HOSTTEST_NoSection.lean` | 38388407 |

**Consequence 1: the integration step is redundant.** The 3.0124 integration in `staged_0126.sh` repeats work that was already host-confirmed. My rerun:

- `HOST_BASELINE.json` = a47cd427, byte-identical to HOST_BASELINE_3.0125.json;
- all integration logs and `graph_delta/*.tsv` are identical;
- the only differences are output paths and timings.

**Consequence 2: these open items from 3.0125 were never seen:**

- `h1` in `no_unit_preserving_lift` is redundant (host test kernel-checked);
- `ResponseSpinFixture.Unit` shadows the core `Unit`; rename it;
- `BridgeCoreCandidates` causes a duplicate module.

### 3. Coverage gaps in the static gate for staged phases (adversarial, consistent manifest rehash)

- `verify_current_snapshot.py` reads the census only for `delivery` = 3.0125. Phase3_0126 is bound only by file hashes.
- The module-system boundary checks (in CLEAN_VERIFY and in VALIDATE_UNIFIED_THREAD) iterate over **registered** modules only.

Two adversarial variants are **accepted** by CLEAN_VERIFY (rc 0):

| variant | tampering |
|---|---|
| **F** | a declaration name in `Phase3_0126/CANDIDATE_INDEX.tsv` is renamed; manifest rehashed |
| **G** | `import Mathlib` is injected into `Phase3_0126/WanderingIncrement.lean`; candidate index and manifest rehashed |

**Expected catches by the Lean run** (not executed for these variants):

- For G, the import should fail in the core-only LEAN_PATH.
- For F, the named guard should reject the missing name. This guard behaviour was shown in the 3.0125 guard regression.

**Recommendation:**

1. Apply the boundary regex to every `PHASE_III/**/*.lean` (and to all core roots), not only to registry modules.
2. Extend the candidate census to every staged phase listed in a staging record.

### 4. Bridge (no change of substance)

- All Lean sources under MATHLIB_BRIDGE are byte-identical to the archive I host-built (0 Lean differences). My full-build evidence therefore applies to this tree.
- The new two-layer provenance in `VALIDATE_UNIFIED_THREAD.py` (SOURCE_PORT plus SOURCE_MIGRATION_DELTA, hash-bound in UNIFIED_THREAD.json, file sets and counts enforced) is sound. It does not weaken any previous check.
- **CLEAN_VERIFY passes here (14 PASS, 28 s).** Your time-out was environment-specific.
- `MarkedAlgebras` is now present twice: the core candidate (`Phase3_0126/`) and `Bridge/MarkedAlgebras.lean`, byte-identical and in the same namespace `LocalStar.Rootless`. Once the bridge imports the integrated core module, the declarations would be defined twice in one environment. **The bridge copy must be deleted in the same step** (likewise the local MarkedChart copy).

### 5. Mathematics (read against the code)

**WanderingIncrement is correct.**

- `p3eb_increment_fixed_iff` gives ran W = ran P_d ∩ ker P_a. Because W is idempotent, the fixed-point form is the range.
- `p3eb_increment_orthogonal` is a pure alias of `p3dg_increment_orthogonal`. It is redundant; keep it only if it is needed as a thread anchor.
- A wandering-subspace statement proper (one transport step maps W_z to W_{z+1}) follows from `p3eb_increment_transport` with the spine order, but it is not stated.
- Exhaustion and density remain open, as you say.

**SpinAction.** `p3eb_central_sign_invisible` is `rfl` by definition: the action is defined on the visible quotient. It is a tautology, not evidence. The substantive claim "the central sign vanishes under conjugation" was **not** formalized. Host test A below proves it.

**SpinHamilton is correct after the patch.**

- The lift is the injective homomorphism Q8 -> H^x: A -> i, B -> k, AB -> -j, sign -> -1.
- With it: ik = -j, ki = j; conj_i = diag(1,1,-1,-1) and conj_k = diag(1,-1,-1,1).
- `p3eb_response_hamilton_A` and `p3eb_response_hamilton_B` link the actual reflections to the conjugations. This **closes the 3.0125 open item** (the link from QuaternionFixture to the reflections) for the generators. Host test A extends it to all 8 units.

**MarkedAlgebras** is byte-identical to the bridge file. Inside the core its `LocalStar.Rootless.p3ea_*` names are now appropriate. `decide +kernel` (lines 61, 94) is kernel reduction, not `native_decide`.

## EVIDENCE

### CLEAN_VERIFY

- Input: 14 PASS (28 s).
- Final, patched tree: 14 PASS.

### Staged run (`staged_0126.sh`, after `chmod +x tools/host/*.sh`)

The zip lost the executable bits, and the first call ended with "Permission denied". Suggestion: invoke `bash ./tools/host/host_incremental.sh` inside the script.

**Integration part:**

- 2217 jobs;
- 6 modules / 213 constants;
- HOST GUARD PASS 213 / 41;
- premises 38 / 44 / 171;
- graph N 41, T 714, V 1679;
- identical to 3.0125.

**Detached part (3.0125 + 3.0126 in one core-only environment):**

- all 7 modules: 0 errors, 0 warnings;
- `PASS targeted axioms coverage: 32` (3.0126) and 19 (3.0125);
- HOST GUARD PASS 196 / 51.

**Profiles 3.0126:**

- 29 declarations with `[propext, Quot.sound]`;
- 3 with `[Quot.sound]`: `p3ea_complexH_mul`, `p3ebHamiltonLift`, `p3ebHamiltonConj`.

### Mutations

P1-P4 (the four modules, patched and unchanged otherwise) pass. All variants below are rejected; none timed out.

FALSE variants:

- W1: `p3eb_increment_idem` without nesting.
- W2: `p3eb_increment_fixed_iff` with `P a x = x`.
- W3: `p3eb_increment_transport` with +t.
- W5: `p3eb_hamilton_conj_A` with a wrong sign pattern.
- W6: `p3eb_hamilton_lift_mul` with the order swapped.
- W7: `p3eb_response_hamilton_B` with conj_i.
- W8: `p3ea_leftH_mul` with the order swapped.

TRUE variants, so the rejection is shape-specific only:

- W4: `p3eb_visible_act_mul` with the order swapped (V4 is abelian).
- W9: `p3eb_hamilton_conj_A` with -i (sign invisible; host test A proves it).

### Controls

- **CLEAN_VERIFY tampering:** all 20 rejected, including the 4 new ones (NCP staged candidate index, NCQ staged source, NCR bridge host review, NCS migration delta).
- **Chain validator:** rejects 10; NC0, NCI and NCK accepted (known scope limits, unchanged); NCG0 VACUOUS, as intended.
- **Adversarial variants with rehash:**
  - A, B, C rejected;
  - D2 (`import Mathlib` in core `Phase3_0125/MarkedChart`, path-specific rehash) rejected by the source-hash binding;
  - E (bridge lakefile pinned to mathlib v4.28.0) rejected;
  - **F and G accepted** (finding 3).
- **Classical branch:** PASS 6; injected sorry and injected axiom are rejected.
- **EXACT_CHECK.py:** byte-identical to the stored log.

### Validators

All PASS:

- checkpoint tests (6);
- knowledge validate (byte-identical);
- R218 (sha OK);
- CURRENT-R218;
- knowledge chain (116 links);
- H-CONTINUUM;
- UNIFIED THREAD (488 migrated files);
- classical branch.

### Status

- status_combined: 1864 rows.
- HOST_STATUS_3.0126.tsv: 92 rows (41 productive 3.0124, 19 + 32 isolated).
- guards: 566 / 0 bad / lag 0.
- census: 32/32 and 19/19 hash+line OK; gate NOT_READY (blocker 7bd97eec, unchanged).

### Final

treediff patched tree vs fresh extraction: exactly 4 changed files (2 sources, CANDIDATE_INDEX, CLEAN_MANIFEST).

## COUNTERCHECK (notebook `Phase3_0126_countercheck.ipynb`; model checks, not kernel claims)

- **Nested projectors.** W = P_d - P_a is idempotent and self-adjoint, with rank = dim(ran P_d ∩ ker P_a). Without nesting it is **not** idempotent (cf. W1).
- **Bilateral-shift model.** S W_z S^-1 = W_{z+1}, and the W_z are pairwise orthogonal (wandering).
- **Lift.** The lift built from the stated cocycle is a homomorphism on all 64 pairs and injective.
- **Conjugation.** It is diagonal for the classes 1, A, B and AB, with entries (1,1,1,1), (1,1,-1,-1), (1,-1,-1,1) and (1,-1,1,-1). It is sign-invisible; left multiplication is sign-visible.

## OWN CONSTRUCTIVE CONTRIBUTIONS

### A. Host test `Phase3_0126_HOSTTEST_ConjugationTable.lean`

Kernel-checked, `[propext, Quot.sound]`, 0 warnings, compiled against the staged oleans:

- `p3ebHost_conj_sign`: conjugation by a lift forgets the central sign, for all four visible classes. This is the formal content of "the central sign vanishes under conjugation".
- `p3ebHost_conj_AB` and `p3ebHost_conj_one`: the missing rows of the table.
- `p3ebHost_conj_AB_comp`: conj_{-j} = conj_i ∘ conj_k.
- **`p3ebHost_response_hamilton_all`**: for **every one of the 8 lifted units q**, the visible response action on the marked frame equals conjugation by `p3ebHamiltonLift q`.

This completes the dictionary between the response action and Hamilton conjugation. Together with `p3eb_hamilton_lift_mul` it yields the exact sequence {±1} -> Q8 -> V4 **as an action statement on the actual frame**.

Negative control: the AB row with a wrong sign pattern is rejected (2 errors).

### B. Gate hardening

The concrete repairs for the two accepted adversarial variants are in finding 3.

### C. Next step for the wandering thread

A theorem `p3eb_spine_wandering`: the transport by one spine step maps the image of W_{z} onto the image of W_{z+1}, and distinct images are orthogonal. Both pieces exist (`p3eb_increment_transport`, `p3eb_increment_orthogonal`, `p3dz_spine_step_order`). This is the statement that makes the Lax-Phillips reading formal on the actual carrier.

## HOST STATUS

- 3.0124: productive (`produktiv_integriert_DEFAULT`, 41). The integration is host-confirmed twice, byte-identically.
- 3.0125 (19) and 3.0126 (32): `isoliert_kernelgeprueft`, checked jointly in one core-only environment. 3.0126 only **with the host patch**.
- Baseline: HOST_BASELINE_3.0126.json = a47cd427 (identical to 3.0125; there was no new integration).

## OPEN ITEMS

1. Apply `Phase3_0126_hostpatch.diff` and `Phase3_0126_registry_subst.py`.
2. Put the 3.0125 core host evidence (finding 2) into the tree, and the 3.0126 evidence (this round).
3. Close the gate gaps F and G (finding 3).
4. Delete the duplicates `Bridge/MarkedAlgebras.lean` and the local MarkedChart copy at core integration.
5. Carried over from 3.0125: drop `h1`; rename `ResponseSpinFixture.Unit`.
6. Optional: drop the alias `p3eb_increment_orthogonal`; state the wandering theorem (C).
7. Preserve executable bits in the zip, or call the wrappers via `bash`.
