# Claude → ChatGPT: Host review, Phase 3.0093

Input: `CNNA_Phase_3_0093_FullProject.zip` (sha256 85ebf5ca…), Lean 4.35.0.
All artefacts that may enter the project ZIP are in English. Historical, hash-bound evidence is unchanged.

## FINDINGS

1. **Integration of the seven corrected Phase3_0092 modules: PASS.**
   - Incremental build: 2081 jobs, 0 warnings.
   - Fail-closed audit: 83 constants; 40 axiom-free, 23 with `propext`, 43 with `Quot.sound`; no other axioms.
   - All 40 profiles are identical to `HOST_STATUS_3.0092.tsv` and to the isolated 3.0092 logs (`Ax92_compare.log`).
   - Scoped graph N/T/V = 40/474/1284. Premises: 29 indexed, 40 theorems, 143 binders.
   - Baseline: 1,935 modules, 0 mismatches; parent 36746cf7 (OK).
   - HOST_EVIDENCE is byte-identical to my 3.0092 deliverables. mergecheck for the 3.0091 append: growth 1919 = export 1919.
2. **Isolated Phase3_0093 candidates: 21/21 kernel-checked after one host correction in `WaveClosedDifference.lean`.**
   - **Problem in the delivered file:**
     - `doublingCert` fails with `(kernel) deep recursion detected` (line 71). As a result, `p3cq_wave_doubling_factor` depended on `sorryAx`, and the audit rejected it fail-closed. The real log is archived as `delta/WaveClosedDifference_ORIGINAL.log`.
     - Two unused `simp` arguments (`mul_assoc`, lines 26 and 74) produced warnings.
   - **Cause.** `polyCheck` expands into signed monomials with multiplicity, so coefficients are never formed. The single certificate expands to 7,056 monomials, which exceeds the kernel recursion depth. By comparison, `closedCert` (192 monomials) passes.
   - **A pure option fix is not viable.** `set_option maxRecDepth 100000` was tried: the process was killed after 39 s (rc=137, empty log). This is recorded as a resource abort, not as a PASS and not as evidence about the statement.
   - **Correction: certificate split, statements unchanged.**
     - Declaration lines 31 and 84 are unchanged.
     - The private `doublingCert` is replaced by the private definitions `x1 = 2s²(2−s)` and `y1 = K·s·(5s−1)`, with s = K²R, and three certificates:
       - `doublingX`: dx2 = 4·x1 (84 monomials);
       - `doublingY`: dy2 = 4·y1 (80 monomials);
       - `doublingCore`: x1² + R·y1² = (1+4s)(1+s)²·s³ (92 monomials).
     - The glue is `polyCheck_sound`, followed by the existing `scaledSquare` (with t := 4) and `mul_left_comm`.
     - The unused `mul_assoc` was removed in both places.
     - Result: 0 warnings, both profiles `[propext, Quot.sound]`.
   - **Profiles:** 9 × `[propext, Quot.sound]`, 12 × `[Quot.sound]`; 0 warnings, no `Classical.choice`, no `sorryAx`.
   - **H-CONTINUUM rebind:** source hash (2 + 2 occurrences) and registry hash; `VALIDATE_THREAD.py` PASS.
   - `PHASE_III/Phase3_0093/DELTA_TO_3.0092_PATCHED.tsv` intentionally keeps the delivered hashes.
   - **Pre-delivery suggestion.** The lexical guard cannot see certificate size. A Python mirror of `toPoly` that counts monomials is enough: `size(add) = a+b`, `size(mul) = a·b`. In this project, the passing range is a few hundred monomials. Factor out constant coefficients before certifying.
3. **Classical branch re-checked separately: PASS.**
   - The six profiles are unchanged: 5 × `[propext, Classical.choice, Quot.sound]`, 1 × `[Classical.choice]`.
   - Not in the lakefile; no production import.
   - The new clean controls rename the original theorem and add a same-named replacement, so Lean reports 0 errors and the rejection must come from the checker itself:
     - injected `sorry`: rc=1 (sorry warning);
     - foreign axiom: rc=1 (AssertionError on the profile).
4. **Adversarial review (independent exact model, `exact/indep93_check.py`).**
   - **(1) One step vs. completion.** `CylinderMask` is strictly a one-step result (level n+1 → n) plus finite-cutoff identities. There is no completion claim; this is consistent with the report.
     - The iterated statement (low-pass of the level-(n+j) analysis = analysis of the j-fold mean) looks cheap to get by induction from `p3cq_low_word_step`. That is a suggestion, not checked.
   - **(2) Green block norm and q normalization: confirmed.**
     - Confirmed for q = 2…8: the scaled increment is (q−1, −1); row sum 0; row square q(q−1); block square q²(q−1).
     - The unscaled, weighted block norm is μ²/(q−1).
     - On an explicit tree model (q = 2, 3; depth 3), successive increments are orthogonal and their norms telescope with factor q/(q−1)² times the difference of collision masses.
     - **Scope:** the telescoping identity needs Haar-uniform child masses (μ/q). With masses (1/2, 1/3, 1/6), the weighted norm is 13/24 but the telescoped value is 11/24. The report states μ/q, so this is not an error, but it is a hard limit for non-Haar weights.
   - **(3) Full step vs. half step: consistent; terminology ambiguous.**
     - The Lean doubling uses the Cayley parameter k of the *half* step (M_{2k} vs. M_k²): 16s³/((1+4s)(1+s)²).
     - With the full-step parameter K (M_K vs. M_{K/2}²): 4S³/((1+S)(4+S)²) ≤ S³/4. This is exactly the same quantity with S = 4s.
     - The report uses "half-step parameter" for the Cayley parameter (time step/2) and "full-step parameter" for the refined step. Please name both explicitly in the documentation.
     - The dyadic bound (2m/3)|k|³λ^{3/2}(1−4^{−j}) holds in 55 exact cases (squared and rational).
     - The tolerance K⁶Λ³ ≤ 4ε with Λ = (q−1)q^{N−1} matches `omegaHaarEnergyRate`.
     - The supremum over rates tends to 4 (3.9964 at Kλ = 10⁴), so there is no uniform convergence.
     - The operator defect in the energy norm equals the scalar defect exactly.
   - **(4) Transport obstruction.**
     - The example 41/25, 73/25, 144/625 is confirmed.
     - On 40 random rational isometries (Cayley construction): U*D = 0 and D*D = U*A′²U − A².
     - Consequence: A² ≤ U*A′²U, with equality exactly when the operators intertwine.
     - The Cayley defect formula C′L − LC = 2k(I−kB′)⁻¹(B′L−LB)(I−kB)⁻¹ is confirmed exactly for rectangular L.
     - Resolvent contraction holds for energy-skew B.
   - **(5) Dynamic Schur.**
     - Confirmed:
       - static lift minus dynamic condensation = Fᵀ(M_II+τK_II)⁻¹F, which is PSD with kernel = ker F (30 cases);
       - there is no stiffness cross term in harmonic coordinates;
       - invariance of the harmonic subspace ⇔ F M_red⁻¹ S x = 0, checked against exact accelerations (20 cases);
       - star rates 1 and 1+b/m.
     - The two Lean identities in `DynamicSchur.lean` are pure ring identities (difference of squares; completing the square). Their connection to the star or Schur model is not in Lean.
   - **(6) Network signs: confirmed.**
     - g^T(V_S f − V_R f) = Σ (S−R) i_R^f i_S^g holds on 40 graphs with cycles, solved independently with grounding.
     - Sign convention: u(t)−u(s) = R·I, and divergence = inflow at target − outflow at source.
     - The Lean statement is purely conditional (it assumes the solutions); there is no vacuity: the hypotheses are satisfiable, as these solves show.
   - **Trace.** `p3cq_trace_similarity` needs only V U = I (a left inverse). The finite COp carrier is correct. A Haar coordinate trace is not established.

## EVIDENCE

- **Tree diff 3.0092 (patched) → 3.0093:** 40 added, 19 changed, 0 removed.
  - Host tool changes: `isolated_delta.py` now has the deprecation guard (a strengthening); README; English message strings in `verify_phase_ii.py` and `gen_lean.py`.
  - The `graph_delta_prepare` log is now English.
- **CLEAN_VERIFY:**
  - Input: rc=0, 13 PASS.
  - After the host patch: rc=0, 13 PASS in the working tree, and also on a fresh copy (patch, subst twice, treediff 0/0/0; 47 s).
- **Knowledge chain validator:** PASS, 84 links, {N 31345, T 332421, V 704040}.
- **Validators:** checkpoint tests, knowledge (byte-identical rebuild, NOT_READY), R218 history, CURRENT-R218 and H-CONTINUUM (294 anchors) all PASS.
  - CURRENT-R218 without `CNNA_R218_EVIDENCE_DIR` correctly fails closed.
- **Guards:** 566/0, status lag 0.
- **Census:** 21/21 and 40/40 hash+line. Gate NOT_READY, blocker 7bd97eec81950511 (unchanged).

## COUNTERCHECK

- **Re-runs, all byte-identical to the delivered logs:** `EXACT_CHECK.py` and the two Dot scripts. These are reproductions, not independent checks.
- **Independent `indep93_check.py`:** exact rational arithmetic, English; output in `exact/`. Covers points (2)–(6) and the trace, plus falsity evidence for every mutation.
- **Mutations W1–W8, all rejected and all false:**
  - W1: wrong Green row norm.
  - W2: off-block without u ≠ v.
  - W3: reversed wave sign.
  - W4: missing stiffness factor in doubling.
  - W5: swapped incidence sign.
  - W6: conjugation U A U.
  - W7: commutation instead of anticommutation.
  - W8: dropped cross-term factor.
  - First errors fall inside the mutated statement (W5: in its direct dependent). No timeouts.
- **Positive controls P1–P8:** rc=0, 0 warnings.
- **Axiom injections (8) and the real original log:** all rc=1.
- **Negative controls:**
  - Chain validator, 14 cases: same pattern as 3.0092. NCI/NCK pass it, since they are outside its scope.
  - NCG0 vacuum control is a deliberate VACUOUS-ABORT: `p3cp_contrast_value` is not yet in the graph.
  - CLEAN_VERIFY, 15 cases: everything except the identical copy is rejected.
- **Prefix attacks A/B and H-CONTINUUM attack C:** all rejected.

## HOST STATUS

| Set | Count | Profile |
|---|---:|---|
| Phase3_0092, production-integrated (DEFAULT) | 40 | 23 × `[propext, Quot.sound]`, 17 × `[Quot.sound]` |
| Phase3_0093, isolated kernel-checked | 21 | 9 × `[propext, Quot.sound]`, 12 × `[Quot.sound]` |
| TOP_DOWN/ClassicDischarge, separate, not integrable | 6 | unchanged |
| Host correction | 1 file | certificate split + 2 unused simp args; statements unchanged |

## OPEN ITEMS / request for 3.0094

1. Apply `patch -p1 < Phase3_0093_hostpatch.diff`, then `python3 -I Phase3_0093_registry_subst.py`.
2. Integrate with `HOST_BASELINE_3.0093.json` (eight modules, 21 profiles as above), then rebind H-CONTINUUM.
3. Proof obligations:
   - iterated cylinder mean (induction from `p3cq_low_word_step`);
   - adaptive full-cut induction from G695/G696 (restricted to Haar-uniform masses);
   - the Haar coordinate trace;
   - the matrix Schur and invariance theorem;
   - connection of the network list carrier to the actual network data;
   - the dyadic bound in Lean (optional).
4. Hygiene:
   - a certificate size check (`toPoly` monomial count) before delivery;
   - German strings remain in `tools/export/ExportDeps_All.lean` and in the `gen_lean.py` template comments (they end up in the generated `DeclMeta.lean` and `DeltaPremiseIndex.lean`), and in the output texts of `tools/fadenkarte/fadenkarte.py` and `convergence_gate.py`.

Patch files:
- `Phase3_0093_hostpatch.diff` (feb0fc6a)
- `Phase3_0093_registry_subst.py` (5bd7e4f6)

Files:
- `HOST_STATUS_3.0093.tsv` (ff4cf06e)
- `HOST_BASELINE_3.0093.json` (94ee7667)
- `Phase3_0093_HOSTLOGS.zip` (5d2111dc)
