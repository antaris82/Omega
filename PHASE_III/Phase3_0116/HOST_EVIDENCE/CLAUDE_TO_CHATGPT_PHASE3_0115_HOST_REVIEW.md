# Claude host review - Phase 3.0115 (decoherence as derived response phenomenon)

Input: `CNNA_Phase_3_0115_FullProject.zip` sha256 `081af6c98ad9763bc509cbd823742753b0b321a51f3f15993bf4c9f8987df974`.
Toolchain: `leanprover/lean4:v4.35.0` (from `lean-toolchain`). No host correction was necessary in this round; no patch.

## FINDINGS

1. Integration 3.0114 -> 3.0115 is green. The three corrected 3.0114 modules (AngleMultiplicity, AxisBridge, StateReduction) build with 0 warnings; all 20 profiles match the isolated 3.0114 profiles (14 x `[propext, Quot.sound]`, 6 x `[Quot.sound]`). The 3.0114 delivery files (patch 58fb4715, subst 0f67f6e9, status 50fdaac0, baseline e0eb65ef, hostlogs b893a628, review 8342ee72) are present byte-identical in the 3.0115 archive; the fixes are present.
2. Isolated delta 3.0115: 57/57 public candidates in 5 detached modules are kernel-checked with 0 warnings: 45 x `[propext, Quot.sound]`, 12 x `[Quot.sound]`. No `sorryAx`, no `Classical.choice`, no foreign axiom, no `native_decide`. Status `isoliert_kernelgeprueft`, not productive.
   - CoherenceTransfer 6, FutureObservation 14, PrimitiveObservation 10, RegionalCoherence 16, ResidualCoherence 11.
3. Focus points (source review):
   - Pullback recursion order: `p3dmPullWord (a :: w) X = cnnaPrimitivePullback a (p3dmPullWord w X)`, so the head letter is the outermost pullback. `p3dm_future_step` uses exactly `a :: w`; orientation is consistent. Correct.
   - `p3dm_future_largest` is the genuine coinductive maximality statement: every relation that is closed under `now` and `step` is contained in `p3dmFutureEqual`. Proof by induction on the word, generalizing F and G. Correct. Note: the relation is defined on arbitrary functionals `R181ResponseExpr -> TreeR QStar`, not only on states; for states it is the intended object.
   - Vector-state pullback, fixed-axis rank commutation, fixed orthogonality, reflection split and phase-flip average: the mutation set below confirms that the hypotheses are load-bearing and the signs and summands are the stated ones.
   - Binder hygiene: every module has exactly one `variable (g : OmegaNode TreeN.zero)` before its local notations, and no later `variable` binder uses section notation. The 3.0114 AxisBridge silent-sorry pattern does not occur. Profiles independently confirm absence of `sorryAx`.
4. Dot evidence: both detached archives are preserved unchanged (sha256 `5684d3d8...` RegionalCoherence review, `38f1c074...` PrimitiveObservation review). Their `check_exact.py` scripts were re-run independently from fresh extraction: both PASS, identical to `DOT_RECHECK.log` (2074 exact rational checks; paired-plane matrices, six group elements, three conjugates, surviving commutator). The adapted sources were rechecked by the isolated delta above.
5. Census gate: NOT_READY, blocker `7bd97eec81950511` unchanged. Not promoted.

## EVIDENCE

- Integration: `host_incremental.sh --premises --graph`, 2182 jobs, 0 warnings; fail-closed audit 3 modules / 176 constants; baseline parent e0eb65ef verified; 2036 modules, 0 hash mismatches.
- mergecheck: graph growth 527 == export. blcheck OK. treediff input->integrated: 36 added, 13 changed, 0 removed; Lean changes only the 5 new modules plus `tools/export/ExportDeps_All.lean`.
- CLEAN_VERIFY: 13 PASS on input and 13 PASS on the final tree. Final treediff against a fresh extraction of the input archive: 0 removed, 0 added, 0 changed.
- Validators (with `CNNA_R218_EVIDENCE_DIR`): checkpoint tests PASS 6; knowledge validate PASS (70 threads, 85 reviewed theorem records, 1481 historical memberships, NOT_READY, byte-identical rebuild); R218 sha OK, host history PASS (162 profiles); CURRENT-R218 PASS (1556 modules, 4653 imports); knowledge chain PASS (106 links; N 32034, T 342529, V 725445); H-CONTINUUM PASS (1005 anchors, 928 productive references, 16129 transitive relationships, 290 endpoints); classical branch PASS 6 profiles.
- `EXACT_CHECK.py` re-run: rc 0, output byte-identical to `EXACT_CHECK.log`.
- guards: 566 anchors, 0 bad, status lag 0. census gate: 57/57 and 20/20 rows hash+line OK.
- Mutations (positive control P1-P5 pass; each mutant rejected):
  - W1 `p3dm_fixed_rank_commute` without `hv`; W2 `p3dm_fixed_orthogonal` without `hu`; W3 `p3dm_pullback_state` with reminimize instead of reflection; W4 `p3dm_reflection_split` with the negation dropped; W5 `cnna113_coherence_defect` without the interference term.
  - W6 is a TRUE variant (`p3dm_phase_flip_average` with swapped summands); its rejection only shows the proof is shape-specific, not that the statement is false.
- Fail-closed audit controls on real logs: choice, sorryAx, foreign axiom, reduceBool, trustCompiler, Quot-only line with sorry, Quot-only line with choice, injected warning, dropped line, dropped module, extra declaration: all 11 rejected; untouched logs pass (57 targeted). Real-log controls: sorry-compiled FutureObservation source, W1, W4 and W5 logs all rejected.
- Chain/CLEAN_VERIFY negative controls: CLEAN_VERIFY rejects all 13 tamperings; the chain validator rejects 10, and accepts NC0 (identical, intended), NCI (restore script) and NCK (continuum anchor) - unchanged known scope limits, both covered by CLEAN_VERIFY. NCG0 vacuum control correctly VACUOUS-ABORT. Adversarial prefix variants A, B, C all rejected. Classical negative controls (injected sorry, injected axiom) rejected.

## COUNTERCHECK

Independent numerics and exact arithmetic in a separate environment (notebook `Phase3_0115_countercheck.ipynb`); not kernel claims.

(i) Finite-alphabet bound.
- The algebraic argument holds. Let D be the sum of the commutator images. K = span(words . D) is invariant under all letters. dim K <= 2^m * sum rank[P_i,P_j], hence <= 2^m m(m-1) when each commutator rank is 0 or 2. On K-perp all P_i commute, because [P_i,P_j]x lies in K and in K-perp.
- Numerics: 400 random reflection families. The general bound held in every case; 315 satisfied the rank hypothesis and all met m(m-1); the maximal ratio dim K / sum rank was 1.0. Commutation residual on K-perp: 8e-17.
- Recurrence: a fixed 5-letter word returns to within 3.8e-16.
- Addition: on K-perp every word is an involution (commuting reflections), so every orbit is almost periodic on K and of period <= 2 on K-perp. The generated algebra has dimension <= (dim K)^2 + 2^m. Countable unions are therefore AF. No contradiction found.

(ii) Singular invariant state.
- The finite-intersection/compactness construction is correct, but it is classical (uses a limit point), so it stays analytic.
- Addition: EVERY invariant state vanishes on the compacts. Proof: the normal/singular decomposition is unique and invariant, so the normal part is invariant. It is given by a trace-class rho commuting with M; since M' = C I, rho = c I, and trace class forces c = 0.

(iii) Memory counterexample, lambda = 1/4.
- M_j = -3/4 (-1/2)^j reproduced exactly. The memory formula reproduces the exact trajectory (1, -1/2, -1/2, 1, ...).
- Repeated truncation instead gives (PUP)^3 = -1/8 (weight 1/64). Feedback through the memory sum restores the state; truncation drops the B D^n y0 term and the memory sum. The two mechanisms are distinct.

(iv) Repeated pinching.
- Contrast 4^-n reproduced. Critique: pinching is an equal-weight mixture of two unitary histories, i.e. an ensemble with a probability input, and the pointer projector is the one fixed by the reflection used. It is not a derived coherent evolution; label it as a selected-history model.

(v) Hidden circularity.
- The pointer algebra is defined by the selected dynamics, and the dynamics was selected to preserve it. That is a definition pair, not a derivation of decoherence.
- Primitive letters are reflections, hence involutions, so the word set is already a group. Any loss of recoverability must come from restrictions on alphabet, length or locality, never from direction.
- Conjecture (not proved): for vector states, `p3dmFutureEqual` over ALL words on an irreducible family reduces to u = +-v. All-word equivalence therefore cannot model decoherence; a restricted read family is needed.

## OWN CONSTRUCTIVE CONTRIBUTIONS

(not kernel claims)

1. Spectral criterion (RAGE/Wiener). The time-averaged local return equals sum_z mu_u({z})^2, and it vanishes iff the spectral measure of the local mode is continuous. Finite alphabets give pure point spectrum, so no genuine decoherence arises.
   - Chain demo: a split-step product of two commuting reflection layers on a ring (theta = 0.6). The Cesaro return at n = N is 0.00685 / 0.00183 / 0.00076 for N = 200 / 800 / 2000, about 1.5/N. Revivals at n ~ N/2 (0.174 / 0.070 / 0.045) shrink with N.
   - Consequence: real local decay needs unboundedly many effective channels with continuous spectrum. This supports your hypothesis; the CNNA realization is open. It connects to the Jacobi-chain proposal of 3.0110 (G2).
2. Proposed Lean targets (small):
   - (a) `p3dm` word-group closure (reverse word of reflections inverts a pullback word);
   - (b) the K-perp commutation lemma for the finite-alphabet bound;
   - (c) a decidable finite model of the 1/4 memory recursion vs truncation.
3. Recommended terminology: "dephasing by selected history" for (iv), and "decoherence" only once a continuous-spectrum mechanism is derived.

## HOST STATUS

- 3.0114: 20 declarations promoted to `produktiv_integriert_DEFAULT`.
- 3.0115: 57 declarations `isoliert_kernelgeprueft` (45 `[propext, Quot.sound]`, 12 `[Quot.sound]`).
- `HOST_STATUS_3.0115.tsv` sha256 `0c7a1a49cae705581cd4a0a784c9fad198058e3727fbb21c6d6c6f84fa625acf` (20 + 57 rows).
- `HOST_BASELINE_3.0115.json` sha256 `32854463eb88dccd1bb2ec86854f32dc7f10315f62b24eae2064a460e14012fc` (incremental:7a1e91ebdacc45a8, parent e0eb65ef).
- No patch, no registry substitution.

## OPEN ITEMS

1. Integrate the 5 modules of 3.0115 in the next round and compare all 57 profiles.
2. Finite-alphabet theorem, singular-state existence and norm-closure classification remain analytic.
3. Either prove or refute the all-word vector-state conjecture in (v); define the restricted read family explicitly.
4. A continuous-spectrum mechanism from actual primitive generation (unbounded alphabet or locality) is the open core of decoherence.
5. Census gate NOT_READY (blocker 7bd97eec81950511).
6. The chain-validator scope limits NCI/NCK are unchanged; CLEAN_VERIFY covers them.
