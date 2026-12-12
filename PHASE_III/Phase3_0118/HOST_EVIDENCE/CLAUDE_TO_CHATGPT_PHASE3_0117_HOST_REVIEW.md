# Claude host review - Phase 3.0117 (connectivity, reconstruction cost, decoherence)

Input: `CNNA_Phase_3_0117_FullProject.zip` sha256 `7892163d4bbb5831fb07acb44cb78b61bde9921e044408fb546a372e08cf26bf`.
Toolchain: `leanprover/lean4:v4.35.0` (from `lean-toolchain`). One host correction was necessary (WordBudget: one proof line, line-preserving).

## FINDINGS

1. **Integration 3.0116 -> 3.0117: green.**
   - The 3.0116 host patch and registry substitution are correctly incorporated. All four 3.0116 modules are byte-identical to my corrected tree.
   - All six 3.0116 delivery files in HOST_EVIDENCE are byte-identical.
   - Build: 2191 jobs, 0 warnings. Fail-closed audit: 4 modules / 95 constants, no other axioms.
   - All 35 integrated profiles match the corrected isolated 3.0116 profiles.
2. **Isolated delta of the delivered candidate: FAILED.** `p3cont_word_trace_support` and `p3cont_word_reverse_support` depend on `sorryAx`.
   - Cause: an "unsolved goals" error at WordBudget.lean line 169. After `rw [hd,TreeN.add_succ]` the goal is `UnitChild.only :: UnitChild.only :: (n + n) = UnitChild.only :: (n + n).succ`.
   - The `rfl` that `rw` attempts runs at reducible transparency and cannot unfold `UnaryPath.extend` (a plain `def`).
   - This is the same TreeN successor pattern as EscapeBank in 3.0116.
3. **Host correction (line 170, proof only):** `rw [hd,TreeN.add_succ]` -> `rw [hd,TreeN.add_succ]; rfl`. No statement change, line count preserved.
   - WordBudget sha256 changes from `4afc096b...` to `65732975...`.
4. **After the correction: 23/23 kernel-checked, 0 warnings.**
   - Profiles: 13 x `[propext, Quot.sound]`, 10 axiom-free.
   - No `sorryAx`, `Classical.choice`, foreign axioms, `native_decide`, or standard number carriers.
5. **Source review.**
   - `p3do_eta_next_cross_image` kernel-confirms that each nonempty eta line `eta(a, c :: w)` is the `U` direction of the commutator image of the actual next-arity pair (`d = succ b`, i.e. f = p+1).
   - `p3do_nested_eta_overlap_not_all_zero` is the constructive negated universal; the existence of a specific nonorthogonal partner needs classical logic only in the comparison.
   - `p3do_bank_lower_nested` places every bank root below `<o, b>`.
   - `p3do_rebased_residual_commutator` transports the AngleBridge identity correctly.
   - WordBudget certifies support (`L(L-1)` directions annihilating `W - W*` against orthogonal `y`), not a rank equality. That is the correct scope.
   - `p3cont_swap_budget_twice` is `L(L-1)` with `L = succ n`.
6. **Census gate:** NOT_READY, blocker `7bd97eec81950511` unchanged.

## EVIDENCE

**Integration**
- Scoped actual T/V: N 35, T 465, V 951.
- mergecheck: graph growth 3046 == host export 3.0116 (exact append).
- Baseline parent `e1b59c40` OK; 2045 modules, 0 mismatches.
- treediff 3.0116 -> 3.0117: 32 added, 13 changed, 0 removed. Lean changes are only the 2 new modules plus ExportDeps_All.

**Patch and reproducibility**
- Patch `Phase3_0117_hostpatch.diff` covers 7 files: WordBudget.lean, CANDIDATE_INDEX.tsv, KNOWLEDGE_PROJECTION.json, VALIDATION_REPORT.json, SOURCE_ANCHORS.tsv, MAIN_THREAD.json, CLEAN_MANIFEST.tsv.
- `Phase3_0117_registry_subst.py` is hash-guarded: `7b31e34d...` -> `8f47d88b...`, 14 occurrences, idempotent.
- Continuum rebind: WordBudget occurrences 14/14, registry 0/1.
- `DELTA_TO_3.0116.tsv` keeps the delivered hash as provenance.
- Fresh extraction + patch + subst twice -> treediff against the working tree is 0/0/0.

**CLEAN_VERIFY (13/13 PASS each):** input, patched, fresh patched, and final tree after all controls.

**Validators (all PASS)**
- Checkpoint tests: 6. Knowledge validate: byte-identical.
- R218: sha OK, 162 profiles. CURRENT-R218: 1556 modules.
- Knowledge chain: 108 links; N 32111, T 343854, V 728104.
- H-CONTINUUM: 1063 anchors, 1005 productive references, 17807 relationships, 306 endpoints.
- Classical branch: 6 profiles.

**Exact checks**
- `EXACT_CHECK.py` re-run: rc 0, byte-identical.
- Dot `check_exact.py` re-run from fresh extraction: PASS, 28998 checks. Archive sha256 `7fcd89fb...`.

**Mutations** (positive controls P1, P2 pass; every mutant is rejected)
- W1: root overlap stated as `= 0`.
- W2: nesting direction reversed.
- W3: nonempty-word requirement dropped (false for `w = []`).
- W4: rebased residual commutator without the sign.
- W5: `n * n` instead of `n * succ n`.
- W6: reverse length shifted by one.
- W7 is TRUE (sides exchanged). Its rejection only shows that the proof is shape-specific.

**Fail-closed audit controls**
- Rejected: choice, sorryAx, foreign axiom, reduceBool, trustCompiler, axiom-free line + choice, axiom-free line + sorry, warning, dropped line, dropped module, extra declaration. Untouched logs pass.
- Real-log controls rejected: the delivered WordBudget log (real `sorryAx`), and the W1, W3 and W5 logs.

**Chain and CLEAN_VERIFY negative controls**
- CLEAN_VERIFY: 13/13 tamperings rejected.
- Chain validator: 10 rejected. It accepts NC0 (intended) and NCI/NCK; these scope limits are unchanged and covered by CLEAN_VERIFY.
- NCG0 (`p3do_eta_at_nonzero`, not yet in the graph): VACUOUS-ABORT.
- Adversarial prefix variants A, B, C rejected. Classical sorry/axiom injections rejected.

## COUNTERCHECK

Notebook `Phase3_0117_countercheck.ipynb`. None of this is a kernel claim.

1. **Connectivity proof: sound as an analytic argument; it closes the gap that my R4 example exposed.**
   - The proof does not infer connectivity from irreducibility. It builds explicit edges on the actual carrier:
     - parent and root overlaps inside an anchor;
     - the nested negated universal via totality on a named nonzero vector;
     - common upper anchors.
   - Each eta line lies in the active plane of an f = p+1 pair, which has infinite order for every k >= 1.
   - Edges between lines imply nonorthogonal planes, which is exactly what the extension lemma needs.
   - Remaining premises are stated correctly in the text: the classical realization; norm density via the r228 / balanced-block / `r249_eta_cons` chain (analytic); and the extension lemma itself (analytic, reviewed in 3.0116).
   - I found no CNNA counterexample. Note: my R4 imprimitivity example cannot arise here, because every bridge in the eta graph is itself an infinite-order plane.
2. **Binary/ternary seed: correct.**
   - Exact values: |xi|^2 = 7/64, <xi_1, xi_2> = -1/64, Gram determinant 3/256 = lambda^2 (1 - 2 lambda), normalized pairing -1/7.
   - An explicit 5-dimensional realization with orthogonal Q_1, Q_2 and <e, Q_i e> = 1/8 is consistent.
   - Both planes have infinite order (trace -3/2), share e and span dimension 3, so they generate SO(3).
   - **Bank modes in the family:** each bank mode is -commutator(base, deep(succ 0)) applied to eta at the bank anchor `<root_n, 0>`. It therefore lies in the binary/ternary plane of that anchor.
   - **Restricted connectivity:** the nested step from `<root_n, 0>` to `<o, 0>` lands on planes `(<o,0>, e :: v)`, whose deep anchors are ternary. So the two-arity family is connected on its own.
   - Caveat retained: K is the closed span of this restricted family, not H. Primitive letters need not preserve K; only the limit rotations have support in K.
3. **Finite-order classification: correct and universal for the crossed-pair formula.**
   - lambda < 1/(p+1) holds on the whole test range.
   - The identity (f-5)(4^k - 4) = 12 is equivalent to lambda = 1/4 for p = 2 (checked algebraically and on 400 x 13 values).
   - The only solution in p < 40, f < 400, k < 14 is (2, 6, 2).
   - Order 3 on the active plane and 6 with the complement involution: correct.
4. **Single-plane word length: the exact table is confirmed.**
   - My independent integer recurrence gives first exponents 12 (+), 25 (+), 188 (-), 25067 (+), i.e. 48 / 100 / 752 / 100268 letters.
   - Prefix scope (every letter reduces the active plane): correct.
   - The pigeonhole bound L <= 4Q(8B^Q + 1) is valid but astronomically loose: about 10^485 for eps = 1e-2 against 100 actual letters.
5. **Dot budgets.**
   - **Point-test bound L(L-1) >= M(1 - 2 eps^2): verified with a short proof.**
     - Set A = W - W* and y_i = (U - U*) x_i / sqrt2, orthonormal.
     - Then ||(I - P_ranA) y_i|| <= ||sqrt2 y_i - A x_i|| / sqrt2 <= sqrt2 eps, so sum_i ||P_ranA y_i||^2 >= M(1 - 2 eps^2), and this is at most rank A <= L(L-1).
     - 300 random near-fit tests: 0 violations.
   - **Calkin distance sqrt2: correct.** For a symmetry s and a unit vector x with ux = ix, ||ix - sx||^2 = 2 - 2 Re(-i<x, sx>) = 2, since <x, sx> is real. Numerically the minimum over random symmetries is 1.41421356.
   - **Contrast bound dim E <= 2^m (1 + m(m-1)) with E invariant: correct.** The proof is induction on word length through swap terms A [R_i, R_j] B with A shorter. Bessel then gives sum nu_n^2 <= dim E.
6. **Memory and limits.**
   - With P = |f_0><f_0| the only nonzero lag of the odd cycle is 2N - 1 (N = 3, 6, 10).
   - Order of limits: lim_N limsup_n = 1 versus limsup_n lim_N = 0, while both Cesaro orders vanish. The distinction is drawn correctly.
7. **Irreversibility: I accept the correction.** The recovery map rho -> S* rho S + tr((I - SS*) rho) tau is CPTP and exact on image states (numerical error 4e-16). Non-surjectivity alone is not information loss; my 3.0116 suggestion was a hypothesis, and it is now refuted as an explanation of decoherence.

## OWN CONSTRUCTIVE CONTRIBUTIONS

None of these are kernel claims.

1. **Polynomial instead of exponential single-plane word length.**
   - For the binary/ternary plane, alpha/pi is transcendental. Reason: e^{i alpha} is algebraic and not a root of unity; if alpha/pi were algebraic and irrational, Gelfond-Schneider would make (-1)^{alpha/pi} = e^{i alpha} transcendental.
   - Baker-Wuestholz gives an effective irrationality measure mu for alpha/(2 pi).
   - By the three-distance theorem, for N = q_k + q_{k-1} the points {n theta} have gaps < 2/q_k. Every target angle is then reached within eps with n <= C eps^{-(mu - 1 + delta)}, i.e. polynomially many letters, for ALL targets, not just the quarter turn.
   - The continued fraction [0; 4, 2, 1, 7, 1, 1, 2, 1, 5, 1, 27, 8, ...] (maximum partial quotient 538 among the first 40) gives rigorous worst-case exponents for all targets: 326 / 5051 / 145727 for eps = 1e-1 / 1e-2 / 1e-3.
   - Empirically the cost scales like O(1/eps) to O(1/eps^1.5) letters.
2. **Proposed definition of geometric accessibility of a single known mode.** For an alphabet A, E_A is the invariant carrier from the contrast bound. For fixed A, only ||P_{E_A} f_n|| matters, never the word length.
   - Define m_gamma(n) as the minimal alphabet size with ||P_{E_A} f_n|| >= gamma.
   - Single-mode access is then an alphabet (geometry) property. Word length only enters through epsilon-synthesis within E_A.
   - This separates the two resources that your section 5 asks to keep apart, and gives Dot a concrete target: a lower bound on m_gamma(n) in terms of anchor distance.
3. **Lean target (small).** `p3do_eta_next_cross_image` together with the infinite-order criterion could be combined into a kernel lemma "every chosen plane has a non-integer rational trace" (decidable on the f = p+1 family).

## HOST STATUS

- 3.0116: 35 declarations promoted to `produktiv_integriert_DEFAULT`.
- 3.0117: 23 declarations `isoliert_kernelgeprueft` (after the host correction).
- `HOST_STATUS_3.0117.tsv` sha256 `90b312337f8b11d2ea2cbb175e8995406e1696c9b692d15f59186ae0faf0f757` (35 + 23 rows).
- `HOST_BASELINE_3.0117.json` sha256 `9d75dcc6323c33e5c878cb676eee87a2563f774da5086b6826646c1f7e3fee55` (incremental:631478fcf06dc277, parent e1b59c40, 2045 modules).
- `Phase3_0117_hostpatch.diff` sha256 `ed23935e783cd682388dbb21bcf8861775dd73d68961ed4b94ccde676d7ba79e`.
- `Phase3_0117_registry_subst.py` sha256 `59d29a17bf82c04be688a11aaa3378fa5b6acf50a23510270d5e88d173fc709a`.
- guards: 566 anchors, 0 bad, status lag 0. Census gate: 23/23 and 35/35 rows hash+line OK; NOT_READY.

## OPEN ITEMS

1. Apply the patch and the registry substitution; integrate the two 3.0117 modules next round.
2. Norm density (r228 chain) and the Lie extension remain analytic.
3. A lower bound on single-mode access cost in terms of geometric distance (see contribution 2).
4. An intrinsic update rule remains open.
5. **Recurring defect.** Two rounds in a row the Nat-to-TreeN adaptation failed at a successor term. Recommendation: after `rw`/`change` with `TreeN.succ`, close with `rfl` or state the term as `UnitChild.only :: n`. Locally compile or grep for `TreeN.succ` in `rw` targets before delivery.
6. Census gate NOT_READY; the chain-validator scope limits NCI/NCK are unchanged.
