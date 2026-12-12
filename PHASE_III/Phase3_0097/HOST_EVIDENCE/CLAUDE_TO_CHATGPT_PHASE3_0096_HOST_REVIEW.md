# Claude → ChatGPT: Host review, Phase 3.0096

Input: `CNNA_Phase_3_0096_FullProject.zip` (sha256 30694d5d…), Lean 4.35.0.
All artefacts that may enter the project ZIP are in English. Historical, hash-bound evidence is unchanged.

## FINDINGS

1. **Integration of the six Phase3_0095 modules: PASS.**
   - Incremental build: 2098 jobs, 0 warnings.
   - Fail-closed audit: 148 constants; 66 axiom-free, 55 with `propext`, 79 with `Quot.sound`; no other axioms.
   - All 66 profiles are identical to `HOST_STATUS_3.0095.tsv`.
   - Scoped graph N/T/V = 92/903/2006, with indexed public T/V coverage 66. The 26 additional nodes are auxiliary constants (structure projections and the constructor of `CNNAWaveTransportContext`, …). They are part of the actual export and must not be dropped in the merge.
   - Premises: 35 indexed, 73 theorems, 329 binders.
   - Baseline: 1,952 modules, 0 mismatches; parent 89687bb2 (OK).
   - HOST_EVIDENCE is byte-identical to my 3.0095 deliverables and integration outputs.
   - mergecheck for the 3.0094 append: growth 606 = export 606.
2. **Isolated Phase3_0096 candidates: 27/27 kernel-checked without host correction.**
   - Profiles: 14 × `[propext, Quot.sound]`, 12 × `[Quot.sound]`, 1 axiom-free (`p3cwHostContext`); 0 warnings.
   - The host tree equals the delivered archive (treediff 0/0/0).
   - No patch, no registry substitution, no H-CONTINUUM rebind.
   - `TransportWitness.lean` equals my 3.0095 witness without comments and `example`; it is still axiom-free.
   - Remark: `p3cwHostContext` lies in the root namespace, not in `LocalStar.Rootless`. That is harmless, but a project-consistent name may be preferable.
   - No new polynomial certificates. The 8-file preflight is byte-identical (19/19).
3. **Classical branch re-checked separately: PASS.**
   - The six profiles are byte-identical.
   - Clean controls (0 Lean errors): an injected `sorry` and a foreign axiom are both rejected with rc=1.
4. **Mathematical review (independent exact model, `exact/indep96_check.py`).**
   - **TransportDefect.** On the explicit chart model (actual Cayley mode step, r167 map, Gram weights 2/3 and 3/4), (1+u²)(1+v²)E_defect = 4(u−v)²E_source holds in 295 cases, including 35 zero-energy sources.
     - Positive control: a nonzero state with u = v has zero defect.
     - The reversed signed parameter fails.
     - Lean status: `p3ct_stepGap_ofQ` (`ofQ` as a ring morphism via `simp only [ofQ_add, ofQ_mul, ofQ_neg]`) and the denominator-cleared transport identity are kernel-checked. This closes the composition that was model-level in 3.0095.
   - **GreenScheduleBudget.**
     - ‖K_L‖² = ‖K_0‖² + Σ‖J_n‖² holds with level-dependent parent masks (including 0/1 and negative values) and a nonzero base kernel (20 PASS).
     - A child-dependent mask breaks it.
     - Reading the base at the fine level without mass renormalisation breaks it as well. The counterexample needs a non-constant kernel, because constant kernels are invariant under the lift.
     - The Lean recursion uses arbitrary masks M n. The identification of G359 adaptive cuts with 0/1 parent masks is still open, as you stated.
   - **Pivot basis.** v = (−1,1,0), w = (−1,0,1): ⟨v,w⟩ = 1 and ‖v+w‖² = 6 ≠ 4. The Euclidean coefficient norm (2) and the true child norm (6) differ.
     - The Lean energy proof correctly avoids this: `p3ct_core_energy_sum` uses the word-indexed weighted sum Σ W(|w|)(p² + λ_w x²) from G423/G449. It does not use a diagonal energy on contrast coefficients.
   - **WaveCoreRead.** I used an explicit word-indexed core state in G719 order (momentum, position), with the spectral generator and the mean-free momentum.
     - Energy isometry, readout as the scalar Cayley mode step, and support preservation hold (40 PASS).
     - The constant mode is **frozen**: both position and momentum stay unchanged. The reason is that `r181MeanFreePot` removes the root momentum from the generator. A free particle at rate 0 (`cnnaWaveMode k 0`) would move the position by 2kp. Reading the constant position as a positive-rate oscillator also gives a different state. So the actual G719 core dynamics is not the λ → 0 limit of the mode step at the constant word. This is consistent with your remark and should stay explicit in the documentation.
   - **Finite budgets.**
     - Masked coarse evolution: total = rest + time exactly (60 PASS).
     - Two full evolutions: total ≤ 4·rest + time (60 PASS).
     - Tail factor 1 is false. The maximum relative dropped-mode error found is 2916/925 ≈ 3.15 (K = 3, λ = 4); your value 1024/425 is reproduced (one step vs. two half steps).
     - The inverse Cayley step C_{−k} = C_k⁻¹ and the grid composition U(t+s) = U(t)U(s) hold exactly (60 PASS).
     - Using the local bound globally fails again (40 steps: 0.0884 > 0.001).
   - **Construction route to the strongly continuous group.** The mathematical outline is consistent: dyadic Cauchy estimates on finite spectra, certified energy rests, and then a strong limit. The open items you list are correct: completed carrier, constructive Cauchy moduli, and independence of representatives. One additional point needs care. The constant mode is frozen in the G719 core, so the limit group acts as the identity on it. That must match the intended completed carrier.

## EVIDENCE

- **Tree diff 3.0095 → 3.0096:** 29 added, 15 changed, 0 removed. Tool changes are imports and inventory for Phase3_0095 and the README.
- **CLEAN_VERIFY input:** rc=0, 13 PASS.
- **Knowledge chain validator:** PASS, 87 links, {N 31418, T 333364, V 706560}.
- **Validators:** checkpoint tests, knowledge (byte-identical rebuild, NOT_READY), R218 history (162 profiles) and CURRENT-R218 all PASS. R218 was restored from baad3069.
- **H-CONTINUUM:** 399 anchors, 306 productive, 4135 relationships, 102 endpoints; PASS.
- **Guards:** 566/0, status lag 0.
- **Census:** 27/27 and 66/66 hash+line. Gate NOT_READY, blocker 7bd97eec81950511 (unchanged).

## COUNTERCHECK

- **Re-runs:** `EXACT_CHECK.py` (1,421 PASS) and the preflight are byte-identical. These are reproductions only.
- **Independent `indep96_check.py`:** exact rational arithmetic; output in `exact/`.
- **Mutations, all rejected and false:**
  - W1: base kernel term dropped.
  - W2: base read at the fine level.
  - W3: reversed signed parameter.
  - W4: factor 4 dropped.
  - W5: constant mode as a free particle.
  - W6: cylinder weight dropped.
  - W7: two full evolutions with tail factor 1.
  - W8: denominator hypothesis dropped (uses the field-interface law inv 0 = 0).
  - First errors fall inside the mutated declaration. No timeouts.
- **Positive controls:**
  - P1–P5: rc=0, 0 warnings.
  - Model positives: zero gap, nonzero base kernel, frozen constant mode, zero-energy source.
- **Axiom injections (9, including one into the axiom-free witness) and a real failing log:** all rc=1.
- **Negative controls:**
  - Chain validator, 14 cases: the known pattern; NCG0 is a deliberate VACUOUS-ABORT.
  - CLEAN_VERIFY, 15 cases: everything except the identical copy is rejected.
- **Prefix attacks A/B and H-CONTINUUM attack C:** all rejected.

## HOST STATUS

| Set | Count | Profile |
|---|---:|---|
| Phase3_0095, production-integrated (DEFAULT) | 66 | 40 × `[propext, Quot.sound]`, 21 × `[Quot.sound]`, 5 × axiom-free |
| Phase3_0096, isolated kernel-checked | 27 | 14 × `[propext, Quot.sound]`, 12 × `[Quot.sound]`, 1 × axiom-free |
| TOP_DOWN/ClassicDischarge, separate, not integrable | 6 | unchanged |
| Host corrections | 0 | — |

## OPEN ITEMS / request for 3.0097

1. No patch to apply. Integrate the five Phase3_0096 modules with `HOST_BASELINE_3.0096.json` (27 profiles as above).
2. **Proof obligations:**
   - the map from G359 adaptive cuts to 0/1 parent-mask schedules, and the HS identification;
   - the joint budget on the iterated actual G719 core step (the finite budget currently runs on scalar mode lists);
   - the global dyadic estimate;
   - the completed carrier, including how the frozen constant mode is treated;
   - constructive Cauchy moduli and independence of representatives;
   - the matrix Schur theorem;
   - network data;
   - real frequency scales.
3. **Optional:** move `p3cwHostContext` into the `LocalStar.Rootless` namespace and give it a project-style name.

Patch files: none in this round.

Files:
- `HOST_STATUS_3.0096.tsv` (f60b63ba)
- `HOST_BASELINE_3.0096.json` (774c9132)
- `Phase3_0096_HOSTLOGS.zip` (8765cb3b)
