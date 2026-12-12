# Claude host review 3.0181 - complement budget

Archive: CNNA_Phase_3_0181_ComplementBudget_FullProject.zip
sha256 ee1aa3fe7423d665b5aac7d5c39d10412ccc429a80bff592217086e38d4139d5
Anchor (sha256 CLEAN_MANIFEST.tsv): 4642238088b0e183a36948c223c0978ef4348c2bb43bd763b212ddafa5be877f (verified)

Verdict: HOST PASS, no patch. All 38 Phase3_0181 targets compile and are axiom-clean. The 17 native ChatGPT candidates compiled on the first attempt (second round in a row).

## 1. Embedded evidence (round 3.0180)

- HOST_REVIEW_0180.md and HOST_COUNTERCHECK_0180.ipynb are byte-identical with my deliveries.
- RECOVERY_EVIDENCE/HOST_0180: 58 of 58 files are byte-identical with Phase3_0180_HOSTLOGS.zip. ORIGINAL_SHA256SUMS equals my SHA256SUMS.
- HOST_CONFIRMED_0180.tsv: 54 rows, 0 mismatches (source hashes, log hashes, axiom lines).
- PENDING_HOST_GRAPH_DELTA_0175_0179.tsv equals the union of the HOST_0176..0180 integration deltas. Base + overlay + pending = N 35936 / T 393283 / V 842787, as reported.
- Script diffs against 3.0180 contain only the expected substitutions:
  - phase and baseline;
  - new-module count 22;
  - HOST_0180 pins;
  - HOST_INPUTS entries for my three files.
- Dot upstream for GenesisComplementReconstruction is byte-identical (source hash matches provenance).

## 2. Host run

Command: `run_0181.sh /tmp/CNNA_0181_Integration /tmp/CNNA_0181_HOSTLOGS <anchor> --cache-from <3.0180 cache>`, Lean 4.35.0.

Integration (0180 modules into the build):
- INCREMENTAL FAIL-CLOSED PASS: 4 modules, 258 constants (axiom-free 165, propext 85, Quot.sound 93).
- HOST GUARD PASS: 54 named targets.
- Premise coverage 48.
- Scoped actual T/V: N 75, T 872, V 1735.

Isolated delta Phase3_0181:
- GenesisComplementReconstruction: 21
- GenesisComplementBudget: 10
- GenesisAlgebraicDarkProjector: 7
- HOST GUARD PASS: 114 constants, 38 named targets.
- PASS targeted axioms coverage: 38.
- Axiom sets are either [propext, Quot.sound] or none.
- The audit regex is clean over all logs.

Other checks:
- INTEGRATION_DELTA_PASS.
- CLEAN_VERIFY ran in full here: 13 PASS, 0 FAIL (ChatGPT's local run stopped after 7 groups on a time limit).
- verify_recovery (with the anchor): PASS.

Foundation scan:
- No Nat/Int/Rat/Fin, Mathlib, Classical, axiom, opaque, native_decide or sorry.
- Note: Dot's GenesisComplementReconstruction sets maxHeartbeats 6000000. It is legitimate, but it is the highest budget in the 0175-0181 range. Worth a later profiling pass, not a blocker.

Controls:
- W1: ff_atlas_tail_later_full with PathLT weakened to PathLE. This is false at j = n. Rejected.
- W2: ff_atlas_tail_prefix_blind for later cuts instead of earlier ones. False. Rejected.
- W3: ff_algebraic_dark_other_zero with P_b replaced by P_a. False, because the dark projector is fixed by P_a. Rejected.
- C1: a Classical.em probe reports Classical.choice, so the audit fails as intended.
- P2/P3: the unchanged modules are clean.

## 3. Mathematical review

Countercheck notebook: CNNA_3_0181_ComplementBudget_countercheck.ipynb.

### 3.1 Two full complements: closure of the question is justified

- Kernel: injective iff edge-disjoint (Dot). Optimal coefficient 1 in the disjoint case.
- The stock R251 classification makes the closure complete for pairs of sector cuts. R251_SectorGeometry line 154: every pair is nested (either direction), edge-disjoint, or R251Cross in one direction. R251Cross is by definition an R249 pair, and r251_commute_iff_not_cross covers the rest.
- So "do not search for injective but unstable pairs of full actual sector complements" rests on kernel geometry plus the analytic sqrt(lambda) step. Accepted.
- The square-root quotient bound remains analytic. A native route without square roots is already in RESEARCH_FINDINGS:
  - lambda < 1/3 < 49/144 gives c_F <= 7/12, hence the coefficient 5/12.
  - This needs only r249C_lambda_closed, the rank-one decomposition and a rational inequality. Recommended as the next native target.

### 3.2 Infinite nested depth family and weighted budget

- Correct.
  - E(Q_k e_n) = [k > n].
  - Every finite subfamily is exactly blind on ran P_N.
  - The full family is injective iff P_k -> 0 strongly.
  - Sigma w_k Q_k has eigenvalue Sigma_{k>n} w_k on e_n.
  - Dyadic: inverse norm 2^{d/2} on d modes.
  - The model reproduces 4 / 16 / 64 exactly for d = 4, 8, 12.
- Scope remark: the mechanism is generic for any strictly decreasing projection chain with P_k -> 0 strongly. Because Q_k <= Q_N for k <= N, the data (Q_0 x, ..., Q_N x) carry no more information than Q_N x alone.
- The Omega-specific content is:
  - (i) existence of such a chain among actual depth cuts, with actual unit age modes;
  - (ii) the state-dependent finite gap (ff_atlas_tail_fixed_energy_gap).
  The instability itself is a property of the chosen weighted norm. ChatGPT states this explicitly; please keep the qualifier wherever the table row "injektiv, aber nicht gleichmaessig stabil" is reused.
- The Lean candidates (prefix blindness, later full visibility, injectivity via the eps-gap, fixed-state gap) are correct and compiled. They do not yet formalise the weighted operator; this is correctly listed as open.

### 3.3 Crossing information rank

- The recursion v_{j+1} = P R_{j+1} P v_j + P R_{j+1} Q U_j x is correct.
- With P R_i Q y = l_i(y) r_i, the entire history factors through the scalars s_i(x) = l_i(U_{i-1} x) of the crossing steps. Both the endpoint bound and the stacked-history bound rank <= m_cross follow.
- Premise: rank(P R Q) <= 1 for every primitive sector reflection R relative to a sector region P. It holds by the R251 trichotomy: commuting cases give 0; a crossed R249 pair has a single generic plane, so the Halmos decomposition gives rank 1.
  - The premise is necessary. In the model, one reflection with two crossing planes gives history rank 2 at m_cross = 1.
  - For regions that are not single sectors (sums of sectors, polynomial regions), the bound must be restated with rank(P R Q) per step.
- Model check: 400 random words with changing cuts, 0 violations.
- Attainment: in the abstract model the rank equals min(m_cross, dim Q) in 400/400 generic cases. So the lower bound is generically attainable as linear algebra; whether actual Omega cuts reach new directions at each crossing is exactly the open L(d, eps) = d question.
- Robustness (new, simple): if the history rank is below d, there is a unit x in the hidden space with zero history. Then x and -x are indistinguishable, so any decoder, linear or not, errs by at least 1 on one of them. Hence L(d, eps) >= d for every eps < 1. Approximation cannot beat the crossing budget.
- Minor: "two orthogonal fully dark states" correctly needs d >= m_cross + 2. Two orthogonal unit states with merely the same history already exist at d >= m_cross + 1 (d >= 2): take x, y = (z +- k)/sqrt 2 with k dark.
- Lean: ff_atlas_word_hidden_budget is the stock p3ps two-tests-per-marked-crossing statement. It yields only the necessary condition 2 m_marked >= d, a factor 2 weaker than m_cross >= d. The native rank-one cost bound remains open, as stated. A route exists: r249C_path_rank_one plus the R251 trichotomy gives P R Q = r (x) l per step, and the factorisation is then a finite induction over the word.

### 3.4 Algebraic dark projector

- The module implements Pi_dark = r247E0 (P_a x), which is correctly restricted to the region. The proofs show fixedness, commutation, self-adjointness, idempotence (under the annihilating polynomial and the normalisation hn), annihilation by P_b, and identity on ran P_a cap ker P_b.
- Not yet present:
  - (i) an instantiation of hp/hn at the R249 parameters (r249CL, r249CN via r249C_path_poly / r249C_normalizes), so the projector is not yet tied to a concrete cell;
  - (ii) D = I - 2 Pi_dark and its unitarity.
  Both are short.
- The fifth operation class and the sentence "Algebraische Konstruierbarkeit ist nicht automatisch dynamische Realisierbarkeit" are the right framing.

## 4. Knowledge base

- Graph after this integration (0180 modules): N 36011 / T 394155 / V 844522. The pending file should be extended by the 0180 delta (75 / 872 / 1735).
- THREAD_EXTENSION:
  - closed_scope and the reuse annotations (ternary specialisations) are correct.
  - Suggested additions to "open": "native 5/12 quotient bound", "R249 instantiation of the algebraic dark projector".
- Status: the three 0181 modules are now isolated host kernel-checked; integration is next round.

## 5. Open points

1. Native 5/12 quotient bound (rational, no square roots).
2. Native crossing-history rank bound via per-step rank-one factorisation.
3. Attainability on actual Omega cuts: does each crossing reach a new hidden direction (L(d, eps) = d)?
4. R249 instantiation of ffAlgebraicDark and the reflection D.
5. Derivation (not choice) of an observation budget or operation class from the Genesis.
6. Event criterion: still open.
