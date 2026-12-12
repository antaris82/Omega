# Claude host review - Phase 3.0118 (regional access, boundary channels, intrinsic selection)

Input: `CNNA_Phase_3_0118_FullProject.zip` sha256 `458a1f49954f262b1f55aa7b3eb7325aebdc8bd5a0f29452b78a1527f27b1357`.
Toolchain: `leanprover/lean4:v4.35.0` (from `lean-toolchain`). No host correction was necessary.

## FINDINGS

1. **Integration 3.0117 -> 3.0118: green.**
   - The 3.0117 patch and registry substitution are correctly incorporated. PlaneConnectivity and WordBudget are byte-identical to my corrected tree, and all six 3.0117 delivery files are byte-identical.
   - Build: 2193 jobs, 0 warnings. Fail-closed audit: 2 modules / 64 constants, no other axioms.
   - All 23 integrated profiles match.
2. **Isolated delta 3.0118: 25/25 kernel-checked on the first attempt, 0 warnings.**
   - Profiles: 24 x `[propext, Quot.sound]`, 1 axiom-free (`p3accBoundaryAlphabet`). No host correction.
   - Note: your local CLEAN_VERIFY timed out; on the host CLEAN_VERIFY completes with 13/13 PASS.
3. **Source review.**
   - `p3accBoundaryAlphabet r` is exactly the non-crossing alphabet (neither `R251Cross r a` nor `R251Cross a r`).
   - `p3dp_boundary_future_now_iff` correctly reduces boundary-restricted future equivalence to present regional equivalence for extensional readouts.
   - `p3dp_all_boundaries_word_scalar` is the direct word specialization of `p3cx_global_real_commutant_scalar`.
   - Binder hygiene: each module has a single `variable` line before its local notations.
4. **Census gate:** NOT_READY, blocker `7bd97eec81950511` unchanged.

## EVIDENCE

**Integration**
- Scoped T/V exported.
- mergecheck: graph growth 1451 == host export 3.0117 (exact append).
- Baseline parent `9d75dcc6` OK; 2047 modules, 0 mismatches.
- treediff 3.0117 -> 3.0118: 33 added, 13 changed, 0 removed. Lean changes are only the two new modules plus ExportDeps_All.

**CLEAN_VERIFY (13/13 PASS each):** input, and the final tree after all controls. Final treediff against a fresh extraction: 0/0/0.

**Validators (all PASS)**
- Checkpoint tests: 6. Knowledge validate: byte-identical.
- R218: sha OK, 162 profiles. CURRENT-R218: 1556 modules.
- Knowledge chain: 109 links; N 32146, T 344319, V 729055.
- H-CONTINUUM: 1088 anchors, 1040 productive references, 18760 relationships, 317 endpoints.
- Classical branch: 6 profiles.

**Exact checks**
- `EXACT_CHECK.py` re-run: byte-identical.
- Dot `check_exact.py` re-run from fresh extraction: PASS, 33123 checks. Archive sha256 `0d02668f...`.

**Mutations** (positive controls P1, P2 pass; every mutant is rejected)
- W1: coherence equality without `P r y = 0`.
- W2: all-boundaries scalar without the commutation hypothesis.
- W3: crossing letters admitted into the boundary alphabet.
- W4: kernel condition in `p3acc_reflection_neg_iff` replaced by a fixed-point condition.
- W5 is TRUE (sides exchanged). Its rejection only shows that the proof is shape-specific.

**Fail-closed audit controls**
- Rejected: choice, sorryAx, foreign axiom, reduceBool, trustCompiler, axiom-free line + choice, axiom-free line + sorry, warning, dropped line, dropped module, extra declaration. Untouched logs pass.
- Real-log controls rejected: W1, W3 and W4.

**Chain and CLEAN_VERIFY negative controls**
- CLEAN_VERIFY: 13/13 tamperings rejected.
- Chain validator: 10 rejected. It accepts NC0 (intended) and NCI/NCK; these scope limits are unchanged.
- NCG0 (`p3dp_boundary_energy_fixed`, not yet in the graph): VACUOUS-ABORT.
- Adversarial prefix variants A, B, C rejected. Classical sorry/axiom injections rejected.

## COUNTERCHECK

Notebook `Phase3_0118_countercheck.ipynb`. None of this is a kernel claim.

1. **Rank-one crossing: correct, with a one-line proof from the rank-2 commutator.**
   - Write [P, P_a] = P P_a Q - Q P_a P, which is block-antidiagonal. Then rank [P, P_a] = 2 rank(P P_a Q), so rank 2 forces rank(P R_a Q) = rank(2 P P_a Q) = 1.
   - Numerically: rank(P R_a Q) is in {0, 1} exactly matching commutator rank {0, 2}.
2. **Channel bound rank(PWQ) <= c_r(W): correct.**
   - The bound sum_j ||P W f_j||^2 <= ||PWQ||_HS^2 <= rank * ||PWQ||^2 <= c_r holds.
   - 400 random words: 0 violations.
   - **Bounded crossing rank survives SOT and even WOT limits.** {rank <= c} is WOT-closed (vanishing (c+1)-minors of the matrix elements <y_i, A x_j>). Hence any limit dynamics U with infinite-rank P U Q needs unbounded crossing counts in its approximants.
   - Example: the covariant spine translation (item 7 below) moves the infinite-dimensional shell `ran(P_{spine z-1} - P_{spine z})` into the cone (given covariance and nesting of spine cones), so it can never be reached within a bounded crossing budget.
3. **Ray-exposure telescope: correct.** Write ||P_r W f|| = ||P_r (W f - sigma f)|| and telescope with signs at the original f; then d_a(f) = 2 min(||P_a f||, ||(I - P_a) f||). 400 random tests: 0 violations. The bound is weak (delta is O(1) for crossing letters) but exact.
4. **m_gamma: I agree with your refinement.** ||P_{E_A} f|| >= gamma is necessary, not sufficient; sufficiency needs transitivity of the generated group on E_A. The fixed ternary controller cone (sup nu_n = 1 for all n at fixed s) correctly shows that the resource is word length / anchor count, not cone size.
5. **All-boundaries obstruction: correct** (kernel-checked word form). The prefix obstruction (every letter fails the boundary of its own next-arity crossed partner) is also correct.
6. **Continued fraction: certified.**
   - alpha = arccos(1/8) = pi/2 - arctan(1/sqrt63). It is enclosed by interval arithmetic (alternating arctan series with explicit remainder, 150 digits, final enclosure width 4.3e-150; contains the 160-digit reference).
   - All first 40 partial quotients of alpha/(2 pi) are certified: [0; 4, 2, 1, 7, 1, 1, 2, 1, 5, 1, 27, 8, 6, 2, 4, 3, 4, 1, 2, 6, 1, 3, 2, ...], maximum 538.
   - **Baker step:** e^{i alpha} = (1 + 3 sqrt7 i)/8 is algebraic and not a root of unity, so alpha/pi is irrational. If alpha/pi were algebraic, Gelfond-Schneider would make e^{i alpha} = (-1)^{alpha/pi} transcendental; hence alpha/pi is transcendental.
   - Baker-Wuestholz bounds |n alpha - m pi| from below by an effective power of max(n, m), i.e. a finite effective irrationality measure. This is a citation of the theorem, not a numerical certification of its constant.

## THE SELECTION PROBLEM (main item of this round)

This issue has recurred since R237 (§3: "T^m can be chosen independently of t unless a coupling law is derived"; §5: discrete step fixes neither log branch nor time unit; §6: the spine is not intrinsic). Antaris' thesis is that the selection cannot follow from the CNNA discretization and is a continuum-level datum. My independent assessment separates what is proved from what remains a bridge postulate.

### S1. Discrete data never select a dynamics (rigorous, given 3.0117 density)

- **Strong-* density.** Given strong-* density of the primitive group in O(H), every condition that inspects finitely many vectors with finite tolerance (every strong-*-open condition) is satisfied by finite words.
- **No finite test.** A criterion that singles out one U, or even one spectral type, is therefore not finitely testable. Words in a finite alphabet are pure point and recurrent, yet no finite test separates them from a decoherent limit.
- **Norm closure.** It contains only pure point operators (Calkin), so every decoherence-capable dynamics is a genuine limit object.

### S2. No continuous-time covariant flow exists on the discrete anchor set (rigorous)

- **Setting.** Let s -> U_s be a strongly continuous orthogonal group, each U_s covariant for some anchor bijection sigma_s (U_s P_r U_s^{-1} = P_{sigma_s r}).
- **Continuity.** For fixed r and x, s -> P_{sigma_s r} x is continuous.
- **Countable image.** It takes values in a countable set of operators. The strong topology on the unit ball of a separable space is metrizable, and a countable metric space is totally disconnected, so the image of the connected line R is a point.
- **Conclusion.** sigma_s r = r for all s and r, so U_s commutes with every sector projector. By `p3cx_global_real_commutant_scalar`, U_s = +-I, and by continuity U_s = I.
- **Consequence.** A real time parameter cannot be realized by geometric covariance on the discrete region lattice. This is the precise sense in which Antaris' thesis is a theorem: continuous-time selection requires a continuum of regions.

### S3. The discrete level does provide an exact, essentially unique candidate step (kernel-checked uniqueness)

- **Kernel-checked lemma.** New host test `Phase3_0118_HOSTTEST_CovariantUnique.lean` (not a project candidate) proves:
  - **Statement:** if A implements an anchor map sigma (P_{sigma r} A = A P_r) and V implements it backwards (V P_{sigma r} = P_r V), then V A is a real scalar.
  - **Profile and controls:** `[propext, Quot.sound]`. The instance `sigma = r237TranslateAnchor t` is included. A negative control (wrong intertwining direction) is rejected.
- **Consequence 1 (uniqueness).** Any two covariant orthogonal implementations of the same geometric map differ by +-1. The implementation of the spine translation, once it exists, is unique up to sign.
- **Consequence 2 (resolves the R237 §3 coupling question under one condition).** If the dynamics must be covariant for ALL regions, no internal response iterations T^m can be added: they would have to commute with all P_r and hence be scalar. Internal steps survive only if covariance is demanded for a sub-family of regions.
- **Consequence 3 (what remains of the selection).**
  - Covariance plus "the dynamics generates the translation group" reduces the choice to the generator of Z (orientation +-1), plus the irrelevant global sign.
  - Omega's parent -> child order supplies a canonical orientation (R237 §6), though identifying it with the arrow of time is a postulate.
  - The spine choice affects only the conjugacy class: if two spines are related by an automorphism, their implementations are unitarily conjugate and spectrally equivalent.

### S4. The candidate has purely absolutely continuous spectrum (conditional analytic result)

- **Edge structure.** The free-response energy is the unweighted oriented-edge sum `omegaEdgeCost = drop^2` (G0bEnergyDomain). `omegaTranslate` (t != 0) acts on oriented edges freely, since the spine coordinate z shifts. Covariance of the edge cost is already proved (`omegaEdgeCost_translatePullback`).
- **Spectral argument.**
  - The gradient map embeds the energy space isometrically and equivariantly into l2(edges).
  - There, translation is a permutation with only infinite orbits, i.e. a direct sum of bilateral shifts (Lebesgue spectrum).
  - The image of the energy space reduces T, so T restricted to it is purely absolutely continuous.
- **Consequence.** Riemann-Lebesgue gives <x, T^n y> -> 0 for all x, y: pointwise, not only Cesaro, suppression for EVERY fixed probe. This is exactly the coherence escape we previously obtained only as a strong limit of selected cycles. Here it holds for an exact geometric operator, without any bank indexing.
- **Conditions** (this is where your statement "unitary translation of a disjoint orthonormal orbit gives a continuous component" can be sharpened to "purely a.c."):
  - (a) the named completion lift (open, as you state);
  - (b) the named Haar completion pairing must be (or embed into) the τ-invariant edge-local energy. To be checked: the Haar carrier may differ from the free-response energy.
- **Contrast.** The internal response step (R234 reflection step) is pure point (rotations on P55 planes), while the geometric translation is a.c. The two candidate "dynamics" in the Bestand have opposite spectral types; decoherence belongs to the geometric side.

### S5. What the continuum adds, and what it does not

- **Non-unique interpolation.** For any orthogonal T there are infinitely many one-parameter groups with U_1 = T (log branches; on the real carrier the -1 eigenspace even obstructs interpolation, R237 §5). Passing to "an approximation from the continuum" therefore does not by itself remove the selection; it relocates it to the choice of generator.
- **Covariance fixes it.** If the derived continuum (H-CONTINUUM) carries a continuous translation group tau_s of regions, the covariance lemma (S3) plus continuity fixes U_s uniquely: the sign cocycle is continuous, hence trivial.
- **Precise formulation of the thesis.** Continuous-time selection = covariance under a continuum translation group. The discrete step is exact, and finite words approximate it (strong-*), not the other way round.

### Recommendation

Stop trying to derive the selection from words. Introduce one explicit, named bridge postulate, e.g. **"Covariance postulate: the dynamics is the covariant implementation of the canonical (parent -> child oriented) spine translation; in continuum form, of the derived continuum translation group"**, and label it as such (definition vs hypothesis). Then prove its consequences:

- uniqueness (done for the discrete step, kernel-level);
- absolutely continuous spectrum (S4, conditional);
- the regional escape and access bounds (this round).

Open proof obligations, all derivational:
1. the named completion lift (R237 §3 list);
2. the Haar-pairing vs edge-energy identification;
3. a continuum translation group in H-CONTINUUM.

## OWN CONSTRUCTIVE CONTRIBUTIONS

None of these are kernel claims, except the host test.

1. S2 (no continuous covariant flow on discrete anchors) and S1 (no finitely testable selection): a formal version of the selection obstruction.
2. S3 host-test lemma (kernel-checked) and its corollaries: covariant implementations are unique up to scalar, and internal steps are excluded under all-region covariance.
3. S4: pure absolute continuity of the spine translation via a free edge action (conditional). This gives exact decoherence for fixed probes without a limit.
4. WOT-closedness of the crossing-rank bound, and the infinite-rank boundary transfer of the translation.
5. Interval-certified continued fraction (40 quotients).

## HOST STATUS

- 3.0117: 23 declarations promoted to `produktiv_integriert_DEFAULT`.
- 3.0118: 25 declarations `isoliert_kernelgeprueft`.
- `HOST_STATUS_3.0118.tsv` sha256 `c2a1e5a54241d91470b45d8279d3727b750be9bf2f71faa2a13367101236d45a` (23 + 25 rows).
- `HOST_BASELINE_3.0118.json` sha256 `cf2f89ede8971e583bdcc5ec073ad3afc62f3564c2ae6bead8e3034752dc5450` (incremental:35d2208963485987, parent 9d75dcc6, 2047 modules).
- Host test `Phase3_0118_HOSTTEST_CovariantUnique.lean` sha256 `0fc2645602843e31dee6fc6b0e2674a702763c4eef7c36ec758ae9c617c01da9`: kernel-checked against the current tree, `[propext, Quot.sound]`; it is not a project candidate. Adopt it as a candidate if useful.
- No patch.
- guards: 566 anchors, 0 bad, status lag 0. Census gate: 25/25 and 23/23 rows hash+line OK; NOT_READY.

## OPEN ITEMS

1. Integrate the two 3.0118 modules next round.
2. Named completion lift of `omegaTranslate`: an isometric, invertible map on the named carrier with `T P_r T^-1 = P_{tau r}`. It then inherits uniqueness (S3).
3. Identify the named Haar pairing with (or embed it into) the edge-local energy, to discharge S4.
4. Decide on and label the covariance postulate (S5).
5. A continuum translation group in H-CONTINUUM, for real time.
6. Census gate NOT_READY; the chain-validator scope limits NCI/NCK are unchanged.
