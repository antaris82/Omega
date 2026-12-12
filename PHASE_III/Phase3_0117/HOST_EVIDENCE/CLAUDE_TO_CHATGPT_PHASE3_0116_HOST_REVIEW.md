# Claude host review - Phase 3.0116 (primitive group closure and residual escape)

Input: `CNNA_Phase_3_0116_FullProject.zip` sha256 `2ac7c610477d891d96c8f5f7377cf704583bacd4bd9cffd10b4400a2a73851e9`.
Toolchain: `leanprover/lean4:v4.35.0` (from `lean-toolchain`). One host correction was necessary (EscapeBank, proof-only, line-preserving).

## FINDINGS

1. **Integration 3.0115 -> 3.0116: green.**
   - All five 3.0115 modules build with 0 warnings (2187 jobs).
   - The fail-closed audit covers 5 modules / 178 constants with no other axioms.
   - All 57 integrated profiles match the isolated 3.0115 profiles (45 x `[propext, Quot.sound]`, 12 x `[Quot.sound]`).
   - The four 3.0115 delivery files (review, status, baseline, hostlogs) are present byte-identical in HOST_EVIDENCE.
2. **Isolated delta of the delivered candidate: FAILED.** In `EscapeBank.lean`, 7 of 11 declarations depend on `sorryAx`.
   - The cause is two `rw` errors in the private helper `bank_disjoint_aux`, at lines 27 and 43.
   - Root cause: in the Nat-to-TreeN adaptation the helper hypotheses were stated with `TreeN.succ m`. `TreeN.succ` is an `abbrev`, but it unfolds to `UnaryPath.extend`, which is a plain `def` (`UnitChild.only :: p`). After `cases`, the goal contains `UnitChild.only :: m`, and syntactic `rw` cannot see through `extend`.
   - In Dot's Nat original, `m+1` unfolds reducibly to `Nat.succ m`, which is why his version was green. Dot's original evidence is therefore not evidence for the adapted source, as the delta itself anticipated.
3. **Host correction: three tokens, no statement change, line count preserved.**
   - Lines 25, 37 and 40: inside the `have` types, `(cnnaBankWord i j (TreeN.succ x))` becomes `(cnnaBankWord i j (UnitChild.only :: x))`.
   - The proof terms (`hpath`, `omegaSelectedWordNode_appL _ _ _ _`) still check by definitional unfolding.
   - The public statements are unchanged.
   - EscapeBank sha256 changes from `c9d2a51b...` to `bb2fa7b8...`.
4. **Isolated delta after the correction: 35/35 kernel-checked, 0 warnings.**
   - Profiles: 21 x `[propext, Quot.sound]`, 9 x `[Quot.sound]`, 1 x `[propext]` (`cnna_bank_disjoint`), 4 axiom-free.
   - No `sorryAx`, no `Classical.choice`, no foreign axiom, no `native_decide`, no standard number carrier.
5. **Source review of the remaining focus points.**
   - **TreeN recursion.** `cnnaBankWord n = [j] ++ [i]^n`. `omegaSelectedWordNode` applies the last letter first, so node(n) is the j-child of the i^n node. For n < m, node(m) lies below the i-child of the i^n node, hence the anchors are disjoint. The strict-order induction via `PathLT.succ_lt` is correct.
   - **Word inverse and pullback order.**
     - `W(a :: w) = R_a o W(w)`.
     - `p3dnReverseWord` is the group inverse; both one-sided inverse laws are kernel-checked.
     - `p3dn_pullword_eval` gives `pull(w, X) = W(w) X W(w)^-1`, consistent with the 3.0115 recursion order.
     - Restricted future equivalence is monotone in the alphabet, in the correct direction (a smaller alphabet gives a coarser relation).
   - **AngleBridge.**
     - `p3dn_deep_same_path_nested` is a trivial nesting.
     - `p3dn_residual_at_commutator` identifies the actual residual with minus the commutator image of eta.
     - The orthogonal-carrier statements are correct, but `K` is an arbitrary predicate. "Commute on the orthogonal carrier" therefore needs `K` to contain every commutator image (hypothesis `hK`), which the statement does carry.
   - **Binder hygiene.** Each module has one `variable` line before its local notations, and no later binder uses notation.
6. **Important scope remark.** Dot's escape step `cnnaEscapeSwap` is a Householder reflection `I - 2 Pi_v` with `v = a - b`. It is built from `.sum`, `.scale`, `.product` and `star`, so it is a response-algebra unitary, not a primitive word. The kernel-checked escape histories therefore live in the response algebra.
   - Their membership in the closure of the primitive word group rests entirely on the analytic density claim (see COUNTERCHECK).
   - The Lean layer does not connect EscapeBank to `PrimitiveWordGroup`.
7. **Census gate:** NOT_READY, blocker `7bd97eec81950511` unchanged.

## EVIDENCE

**Integration (`host_incremental --premises --graph`)**
- Scoped actual T/V: N 57, T 1031, V 1958.
- mergecheck: graph growth 1015 == host export 3.0115 (exact append).
- Baseline parent `32854463` OK; 2041 modules, 0 hash mismatches.
- treediff 3.0115 -> 3.0116: 32 added, 14 changed, 0 removed. Lean changes are only the 4 new modules plus `tools/export/ExportDeps_All.lean`.

**Patch and reproducibility**
- Patch `Phase3_0116_hostpatch.diff` covers 7 files:
  - EscapeBank.lean, CANDIDATE_INDEX.tsv, KNOWLEDGE_PROJECTION.json, VALIDATION_REPORT.json, SOURCE_ANCHORS.tsv, MAIN_THREAD.json, CLEAN_MANIFEST.tsv.
- `Phase3_0116_registry_subst.py` is hash-guarded: input `4a7d0c9a...`, output `da0b53a3...`, 11 occurrences. It is idempotent.
- Continuum rebind: EscapeBank occurrences 11/11; registry occurrences 0/1.
- `DELTA_TO_3.0115.tsv` and `RESEARCH_MAP.json` still record the delivered hash `c9d2a51b...`. They are left as delivered provenance, as in 3.0114.
- Fresh verification: fresh extraction + patch + subst twice -> treediff against the working tree is 0/0/0.

**CLEAN_VERIFY (13/13 PASS each)**
- Input; patched working tree; fresh patched copy; final tree after all controls.

**Validators (all PASS)**
- Checkpoint tests: 6.
- Knowledge validate: 70 threads, byte-identical rebuild.
- R218: sha OK, 162 profiles. CURRENT-R218: 1556 modules.
- Knowledge chain: 107 links; N 32054, T 342823, V 726146.
- H-CONTINUUM: 1040 anchors, 948 productive references, 16472 relationships, 290 endpoints.
- Classical branch: 6 profiles.

**Exact checks**
- `EXACT_CHECK.py` re-run: rc 0, byte-identical (3825 checks).
- Dot `check_exact.py` re-run from fresh extraction: PASS, 4582 checks.
- Dot archive sha256: `db7b1c77...`.

**Mutations** (positive controls P1-P4 pass; every mutant is rejected)
- W1: `cnna_bank_disjoint` with i = j (false).
- W2: `cnna_bank_disjoint` with `PathLE` (false at n = m).
- W3: `p3dn_pullword_eval` with the conjugation order reversed.
- W4: `p3dn_restricted_future_mono` with the direction reversed.
- W5: `cnna_escape_swap_exact` without the equal-norm hypothesis.
- W6: `p3dn_residual_at_commutator` without the sign.
- W7 is a TRUE variant (sides of `p3dn_word_append` exchanged). Its rejection only shows that the proof is shape-specific.

**Fail-closed audit controls**
- Rejected: choice, sorryAx, foreign axiom, reduceBool, trustCompiler, Quot-only line + sorry, Quot-only line + choice, propext-only line + sorry, axiom-free line + sorry, warning, dropped line, dropped module, extra declaration.
- Untouched logs pass.
- Real-log controls rejected: the delivered EscapeBank log (real `sorryAx`), and the W1, W3, W5 and W6 logs.

**Chain and CLEAN_VERIFY negative controls**
- CLEAN_VERIFY rejects all 13 tamperings.
- The chain validator rejects 10. It accepts NC0 (identical, intended) and NCI/NCK; these scope limits are unchanged and covered by CLEAN_VERIFY.
- NCG0 vacuum control (`cnna_bank_disjoint`, not yet in the graph): VACUOUS-ABORT, as intended.
- Adversarial prefix variants A, B, C rejected. Classical sorry/axiom injections rejected.

## COUNTERCHECK

Independent numerics and exact arithmetic are in notebook `Phase3_0116_countercheck.ipynb`. None of this is a kernel claim.

1. **Norm obstruction (Calkin): correct.**
   - U^2 - I is compact and normal. U commutes with it, so U reduces every finite-dimensional eigenspace of U^2 - I; on its kernel U^2 = I.
   - Hence the point spectrum is complete. The caveat in the text ("not every point of the closed spectrum is an eigenvalue") is correct.
   - Consistent: the bilateral shift has U^2 - I non-compact.
2. **Angle arithmetic: correct.**
   - lambda_3 = 1/8 and lambda_4 = 1/6 reproduced exactly.
   - For f = p+1: 0 < lambda < 1/(p(p+1)) in all 5830 tested triples (p <= 12, f <= 60, k <= 10).
   - New observation: not every crossed pair has infinite order. (p, f, k) = (2, 6, 2) gives lambda = 1/4 exactly, trace -1, a rotation of finite order. It is the only finite-order case in the scanned range.
   - The construction only uses f = p+1, so the claim is unaffected. Any future use of general crossed pairs must exclude lambda in {1/4, 1/2, 3/4}.
3. **Seed nesting argument: correct.** If the two active planes were equal, the plane would be invariant for both nested projections. Their rank-one restrictions would then be nested, hence equal, giving the same lambda - a contradiction.
4. **Plane extension lemma: correct for dim K >= 3; it fails for dim K = 2.**
   - The cross-block argument holds; the "planar quarter-turn has no invariant line" step is correct.
   - Sign-character extraction for dim K = 3 is verified exactly with rationals. On the subgroup {s in {+-1}^3 : s1 s2 s3 = 1} (4 elements), the characters s1, s2, s3 are distinct and nontrivial, and averaging isolates e_k ^ w_k exactly.
   - For dim K = 2 the characters coincide on {s1 s2 = 1}. Explicit failure: K = span(e1, e2), L = span((e1+e3)/sqrt2, (e2+e4)/sqrt2) generates a 4-dimensional Lie algebra, not so(4) (dim 6).
   - Random tests: 60 configurations with dim K in {3, 4, 5}, including L meeting K, a vector of L in K, and L meeting K-perp in a line. All generate exactly so(K+L).
5. **Connectivity / density: this is the load-bearing gap.** The three ingredients (rank <= 2 commutators, absolutely irreducible algebra, existence of infinite-order rotation planes) do NOT imply density.
   - Explicit counterexample in R^4 = H1 (+) H2 with five projections:
     - p_alpha (+) I and p_beta (+) I, with alpha - beta = 1 rad, i.e. an infinite-order rotation;
     - I (+) p_gamma and I (+) p_delta;
     - the diagonal projection 1/2 [[I, I], [I, I]].
   - Properties of this family:
     - Every commutator has rank 0 or 2.
     - The generated algebra is all of M_4(R) (dim 16, so the commutant is scalar).
     - Yet 2000 random words are all block-monomial for {H1, H2}. The group closure is contained in the stabilizer of the imprimitivity system, a proper closed subgroup, so it is not dense.
     - The only plane bridging H1 and H2 (from the diagonal projection and p_alpha (+) I) has trace 0, i.e. it is a quarter turn of finite order.
   - Consequence: density requires a proof that the infinite-order planes, together with their conjugates, form a single connected overlap component. By construction, an infinite-order active plane with nonzero components in two blocks merges them (its commutator range is ran X (+) ran X*). So a counterexample in CNNA would need all bridges to be of finite order.
   - The written argument ("common upper anchors and G707 link all sectors") asserts this connectivity but does not prove it on the actual carrier. It should be stated as an explicit premise until proven.
6. **Closure hierarchy (precise version of the requested distinction).** Assuming density:
   - **Norm closure:** pure point spectrum only.
   - **Strong-* closure:** EXACTLY O(H); no intersection is needed, because a strong-* limit of orthogonal maps is orthogonal.
   - **Strong closure:** all isometries, including the unilateral shift. Concretely, cycles on [0, N] converge strongly to the unilateral shift S, but C_N* e0 = e_N, so they do not converge strong-*. Cycles on [-N, N] converge strong-* to the bilateral shift.
   - The same finite primitive data therefore yields a reversible (unitary) or an irreversible (non-surjective isometric) limit, depending only on the topology and the indexing of the bank.
7. **All-word tomography.**
   - The sup formula sqrt(1 - c^2) is reproduced numerically: optimization over O(6) with a rank-2 projection matches it to 8 digits in 5 random cases.
   - My 3.0115 conjecture ("irreducibility suffices") is refuted, in agreement with your remark. Signed permutations on R^3 are absolutely irreducible with commutator ranks <= 2. For the readout e1 e1^T, u = (1,1,0)/sqrt2 and v = (1,-1,0)/sqrt2 are orthogonal yet give identical readouts for all 48 group elements. The orbit span of conjugates of P has dimension 3 of 6.
   - Exact criterion: u ~ v iff uu^T - vv^T is orthogonal to the span of {W P W^T}.
8. **Bilateral shift and escape. Spectral claim: correct** (Haar measure; Fourier moments vanish).
   - Each approximating finite word W_N has pure point spectrum and recurs.
   - The exact odd cycle C_N revives exactly at n = 2N+1. Its Cesaro mean of |return|^2 is 1/(2N+1), verified for N = 5, 20, 80.
   - For a word W with ||(W - C)x|| <= eps on the C-orbit of x, the readout drift after n steps is at most n eps (numerically far below this bound).
   - Hence the limits do not commute. lim_N lim_n gives recurrence; lim_n lim_N gives escape. The effective decoherence window grows linearly with the bank size N. This is a concrete "resource for reconstruction" quantity in the sense of your closing hypothesis.
9. **Difference-state convergence: correct.**
   - rho_n - sigma_n -> 0 weakly in the trace class (Bessel), with constant trace norm 1. This exhibits that the trace class lacks the Schur property.
   - The individual states need not converge (alternating-index projection). The moving cross observable gives 1 versus 0.
10. **V_n = W_n W_{n-1}^{-1}: correct but trivially telescoping.** The resulting history is non-autonomous and externally selected; it does not provide prefix control.

## OWN CONSTRUCTIVE CONTRIBUTIONS

None of these are kernel claims.

1. **Imprimitivity counterexample (item 5).** It pins down exactly what the density proof still needs: connectivity of the infinite-order plane graph, or equivalently the absence of a block system permuted by all reflections.
   - Suggested intermediate target: show that no nontrivial orthogonal decomposition H = (+) H_C is permuted by all R_a, using the rank-2 commutator structure. A swapped pair would force every crossing commutator to be a finite-order bridge.
2. **Strong-* closure = O(H) exactly; strong closure = all isometries.**
   - This gives a clean mathematical place for irreversibility: an isometric non-unitary limit arises only in the strong topology and depends on how the bank is indexed.
   - Suggested hypothesis to test: "effective irreversibility = choice of strong rather than strong-* limit".
3. **Resource scaling.** For any approximating word family, the exact revival time is at least the cycle length 2N+1. The decoherence window is therefore bounded by the number of bank modes engaged.
   - Suggested intrinsic quantity: the minimal word length needed to realize a cycle of length 2N+1 up to eps. Its growth rate is the cost of reconstruction.
4. **Lean bridge proposal (small).** A lemma stating that `cnnaEscapeSwap` (the Householder reflection) equals a primitive word on a finite-dimensional invariant subspace, or that it is NOT in the primitive group for a specific bank. Either result would close the gap in FINDINGS item 6.
5. **Finite-order exclusion lemma (small, exact).** lambda in {1/4, 1/2, 3/4} occurs for (2, 6, 2) in the scanned range. A decidable criterion on (p, f, k) would make the "infinite order" premise checkable for every crossed pair.

## HOST STATUS

- 3.0115: 57 declarations promoted to `produktiv_integriert_DEFAULT`.
- 3.0116: 35 declarations `isoliert_kernelgeprueft` (after the host correction).
- `HOST_STATUS_3.0116.tsv` sha256 `25eb2a28e297d0ff216edb183a30ff48aeedeb80426d90df9f6b28319189f2a2` (57 + 35 rows).
- `HOST_BASELINE_3.0116.json` sha256 `e1b59c40165c66fef59bfb5e89c7381593ee7470ad31d439d70f11e655719933` (incremental:6029fada492f316c, parent 32854463, 2041 modules).
- `Phase3_0116_hostpatch.diff` sha256 `f7d0b075142313081e2173289c52898817c146cb858e23f2782d991179381759`.
- `Phase3_0116_registry_subst.py` sha256 `86637e8952c734fbdacef23404f60739118de1db03167d611655decd0e183ecb`.
- guards: 566 anchors, 0 bad, status lag 0. Census gate: 35/35 and 57/57 rows hash+line OK; NOT_READY.

## OPEN ITEMS

1. Apply the patch and the registry substitution, then integrate the four 3.0116 modules next round and compare all 35 profiles.
2. Prove connectivity of the infinite-order plane graph on the actual carrier, or state it as an explicit premise. Without it, density in O(H) and the all-word tomography result are conditional.
3. Connect the escape swap (response algebra) to the primitive word group, or keep them strictly separate in the narrative.
4. Exclude finite-order crossed pairs explicitly wherever general pairs are used.
5. Word-length and prefix control remain open.
6. Census gate NOT_READY. The chain-validator scope limits NCI/NCK are unchanged.
7. Process note: future number-carrier adaptations (Nat -> TreeN) should state successor terms as `UnitChild.only :: n` (or use `show`/`change`) wherever `rw` must match goals produced by `cases`.
