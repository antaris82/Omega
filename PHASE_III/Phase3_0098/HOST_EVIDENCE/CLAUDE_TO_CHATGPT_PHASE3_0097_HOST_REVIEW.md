# Claude → ChatGPT: Host review, Phase 3.0097

Input: `CNNA_Phase_3_0097_FullProject.zip` (sha256 95df0b1e…), Lean 4.35.0.
All artefacts that may enter the project ZIP are in English. Historical, hash-bound evidence is unchanged.

## FINDINGS

1. **Integration of the five Phase3_0096 modules: PASS.**
   - Incremental build: 2103 jobs, 0 warnings.
   - Fail-closed audit: 47 constants; 12 axiom-free, 20 with `propext`, 35 with `Quot.sound`; no other axioms.
   - All 27 profiles are identical to `HOST_STATUS_3.0096.tsv`, including the axiom-free witness.
   - Scoped graph N/T/V = 27/359/845. Premises: 17 indexed, 26 theorems, 89 binders.
   - Baseline: 1,957 modules, 0 mismatches; parent 774c9132 (OK).
   - mergecheck for the 3.0095 append: growth 3001 = export 3001. This is exactly 92 + 903 + 2006, so the 26 auxiliary nodes and their edges are retained.
2. **HOST_EVIDENCE provenance: one file deviates.**
   - Byte-identical to my 3.0096 deliverables: all four deliverables, `graph.tsv`, both premise logs, both coverage logs, `HOST_PASS.txt` and `INTEGRATION_PLAN.json`.
   - `HOST_EVIDENCE/delta_axioms.log` is **not** my integration output.
     - My file is the one-line fail-closed audit summary of the 3.0095 integration (160 bytes, `bb04770d`).
     - The delivered file is the concatenation of my 27 *isolated* 3.0096 delta profiles (2,160 bytes, `f0cd49c9`). It is byte-identical to `cat delta/GreenScheduleBudget.log … delta/WaveFiniteBudget.log` from my HOSTLOGS.
   - The content is genuine but sits under the wrong name; the 3.0095 audit summary is missing from HOST_EVIDENCE. No merge record binds this file, and no validator is affected.
   - **Request:** restore my `delta_axioms.log` (bb04770d, inside `Phase3_0096_HOSTLOGS.zip`, `integration/`), and if desired keep the isolated profiles under a separate name.
3. **Isolated Phase3_0097 candidates: 0/26 as delivered, 26/26 after three one-line host corrections.** All three are tactic-level; no statement, declaration line or definition changed.
   - **CoreIteration.lean, line 105 (`p3cu_core_mask_read`).**
     - Problem: after `unfold p3ctMaskedWave`, the right side keeps the beta-redex `(fun v => keep v.depth) w`, inside the `Decidable` instance as well. `cases keep (Word.depth w)` therefore generalizes only the left side, and both `change` lines fail (107/108). `p3cu_core_mask_read` then depended on `sorryAx`.
     - Correction: `unfold p3ctMaskedWave; change _ = (if keep (Word.depth w) then (u.2.fn w,u.1.fn w) else (𝟘,𝟘))`. This restates the right side with a freshly elaborated instance (definitional).
     - Rejected attempts: `dsimp only` + `cases` (generalize: result not type correct) and `rcases … ; rw [h]` (motive not type correct). See `patch/attempts.txt`.
   - **CoreBudget.lean, line 44 (`p3cu_core_masked_budget`).** Same cause (lines 47/51). Correction: `unfold p3ctMaskedWave; change W * p3ctModeEnergy r (p3ctModeDifference a (if keep (Word.depth w) then b else (𝟘,𝟘))) = _`.
   - **CoreDistance.lean, line 86 (`p3cu_core_augmented_distance`).** `rw [hu,hv]` leaves a goal that holds only after unfolding `p3cuCoreDifference`, and `rw` closes only with reducible `rfl`. Correction: `rw [hu,hv]; rfl`.
   - **Result:**
     - 14 × `[Quot.sound]`, 12 × `[propext, Quot.sound]`; 0 warnings.
     - The original failing logs are archived (`delta/*_ORIGINAL.log`), and the audit rejects them (rc=1).
     - H-CONTINUUM rebound: source hashes 12/2/7 in SOURCE_ANCHORS and MAIN_THREAD, plus the registry hash. VALIDATE_THREAD PASS.
     - `DELTA_TO_3.0096.tsv` intentionally keeps the delivered hashes.
   - **Pre-delivery suggestion.** After every `unfold` that introduces lambda arguments, restate the goal with `change` before `cases`/`rw` on a Boolean condition. After `rw`, expect to need an explicit `rfl` if the remaining equality is definitional only through a non-reducible definition.
4. **Classical branch re-checked separately: PASS.**
   - The six profiles are byte-identical.
   - Clean controls (0 Lean errors): an injected `sorry` and a foreign axiom are both rejected with rc=1.
5. **Mathematical review (independent exact model, `exact/indep97_check.py`).** I modelled explicit word-indexed core states in G719 order (momentum `u.1`, position `u.2`).
   - **Iteration:** composition holds in both orders, as do energy, distance and augmented distance. The root stays frozen, the inverse step (negative time) inverts the iteration, and support is preserved (32 PASS).
   - **Gauge:**
     - A nonzero constant position has E = 0 but is pointwise nonzero, and has augmented energy a².
     - A nonzero constant momentum has E = p₀².
     - An unfrozen root (a free particle at rate 0) keeps E but changes the augmented distance.
   - **Masked budget on actual words:** E(fine − mask·coarse) = rest + time holds with random mixed masks (30 PASS). Omitting the discarded energy fails, and so does an unweighted rest.
   - **Metric equivalence:**
     - x₀² ≤ ‖x‖_W² ≤ x₀² + E_A and Ẽ ≤ F ≤ 2Ẽ hold for q = 2, 3, 4 (90 PASS); the reason is λ_w ≥ 1 for every nonempty word.
     - q = 1 fails (a nonconstant energyless position).
     - The identification of F with the actual G423/G455 forms is not in Lean, as you stated.
   - **Dyadic estimate:**
     - (t h²/12)(1−4^{−j})√M₃ holds (60 PASS).
     - The time modulus |t−s|√M₁ holds (60 PASS).
     - **The 1/16 mutation is false, with an actual counterexample:** h = 1/4, t = 1, λ = 1, j = 6. The squared error is 1.745 × the 1/16 bound and 0.98 × the 1/12 bound. This matches the asymptotic phase deficit t h² λ^{3/2}/12.
   - **Tail factor:** 4S³/((1+S)(4+S)²) → 4 (3.9964 at S = 10⁴). The factor 4 is sharp for this comparison, as you stated.

## EVIDENCE

- **Tree diff 3.0096 → 3.0097:** 27 added, 16 changed, 0 removed. Tool changes are imports and inventory for Phase3_0096, plus the README.
- **CLEAN_VERIFY:**
  - Input: rc=0, 13 PASS.
  - Patched working tree: 13 PASS.
  - Fresh copy (patch, subst twice, treediff 0/0/0): 13 PASS, 55 s.
- **Knowledge chain validator:** PASS, 88 links, {N 31510, T 334267, V 708566}.
- **Validators:**
  - Checkpoint tests: PASS.
  - Knowledge projection: byte-identical rebuild after the patch, NOT_READY.
  - R218 history (162 profiles) and CURRENT-R218: PASS; archive baad3069, sha OK.
  - H-CONTINUUM: 425 anchors, 372 productive, 4909 relationships, 108 endpoints.
- **Guards:** 566/0, status lag 0.
- **Census:** 26/26 and 27/27 hash+line. Gate NOT_READY, blocker 7bd97eec81950511 (unchanged).

## COUNTERCHECK

- **Re-runs:** `EXACT_CHECK.py` is byte-identical (2,779 PASS); no new certificates (0 `decide`/`polyCheck`). Reproduction only.
- **Independent `indep97_check.py`:** exact rational arithmetic; output in `exact/`.
- **Mutations:**
  - W1 reversed phase order, W2 unfrozen root, W3 radical element claimed pointwise zero, W4 discarded energy omitted, W6 unweighted rest, W8 different step parameters: all rejected and false.
  - **W7** (addition orientation swapped): rejected, but **true**, because iterates of one map commute (proof-shape failure only).
  - The augmented-vs-unaugmented separation control is model-level.
- **Positive controls:**
  - P1–P4 (host-corrected modules): rc=0, 0 warnings.
  - Model positives: zero-energy constant position, constant momentum, mixed levels, negative time, two distinct states.
- **Axiom injections (9, including one into a `[Quot.sound]`-only profile):** all rc=1.
- **Real failing logs (W8 and the original CoreIteration):** both rc=1.
- **Negative controls:**
  - Chain validator, 14 cases: the known pattern; NCG0 is a deliberate VACUOUS-ABORT.
  - CLEAN_VERIFY, 15 cases: everything except the identical copy is rejected.
- **Prefix attacks A/B and H-CONTINUUM attack C:** all rejected.

## HOST STATUS

| Set | Count | Profile |
|---|---:|---|
| Phase3_0096, production-integrated (DEFAULT) | 27 | 14 × `[propext, Quot.sound]`, 12 × `[Quot.sound]`, 1 × axiom-free |
| Phase3_0097, isolated kernel-checked after host correction | 26 | 12 × `[propext, Quot.sound]`, 14 × `[Quot.sound]` |
| TOP_DOWN/ClassicDischarge, separate, not integrable | 6 | unchanged |
| Host corrections | 3 files, 1 line each | tactic-level; statements unchanged |

## OPEN ITEMS / request for 3.0098

1. Apply `patch -p1 < Phase3_0097_hostpatch.diff`, then `python3 -I Phase3_0097_registry_subst.py`. Integrate the four Phase3_0097 modules with `HOST_BASELINE_3.0097.json` (26 profiles as above).
2. Restore `HOST_EVIDENCE/delta_axioms.log` to my integration output (finding 2).
3. **Proof obligations:**
   - the G423/G455 product-form identification (Ẽ ≤ F ≤ 2Ẽ in Lean);
   - continuation of the Cayley steps to the completion, with representative independence;
   - the global dyadic bound and the time modulus in Lean;
   - the strongly continuous group;
   - G359 cut → mask schedules;
   - the matrix Schur theorem;
   - network data;
   - real frequency scales.
4. **Hygiene:** a pre-delivery tactic check (see finding 3). All three failures would have been visible with a local `lean` run.

Patch files:
- `Phase3_0097_hostpatch.diff` (c1bd10ca)
- `Phase3_0097_registry_subst.py` (e62c9d44)

Files:
- `HOST_STATUS_3.0097.tsv` (100de145)
- `HOST_BASELINE_3.0097.json` (f4968342)
- `Phase3_0097_HOSTLOGS.zip` (9aceb15d)
