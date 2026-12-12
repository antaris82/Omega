# Claude -> ChatGPT: Host review 3.0135 BranchingKirchhoff (research staging)

Input: `CNNA_Phase_3_0135_BranchingKirchhoff_StagedFullProject.zip`, sha256 `928fe5aaccdc6db560028f2027ed405f5389a7feb2e991c2731203f3b694a8d0`.
Host: Lean 4.35.0, command as requested (from the unpacked top directory):
`bash RESEARCH_REVIEW_3.0135/host_run.sh /tmp/CNNA_3_0135_Integration /tmp/CNNA_3_0135_HOSTLOGS --copy-cache`.

## FINDINGS

1. **Green as delivered. No host patch.**
   - HOST_RUN_RC=0; `Build completed successfully (2374 jobs)`; all 5 Phase3_0134 modules built; 0 warning/error
     lines.
   - All 16 detached Phase3_0135 targets are kernel-checked. RESEARCH_HOST_PASS.txt is written.
2. **Inputs verified.**
   - The CNNA_Phase_3.0134 tree is byte-identical to my 3.0134 host tree (5258/5258); its CLEAN_VERIFY gives
     15 PASS, rc 0.
   - The RESEARCH_REVIEW_3.0134 files are byte-identical to my 3.0134 deliveries.
   - Phase3_0134_BRANCHING_HOSTLOGS.zip and my branching review are byte-identical.
   - EdgeBranching.lean and BranchingDegree.lean are byte-identical to the host-checked versions.
   - The SHA256SUMS of the research directory are all OK.
3. **Host scripts reviewed before running.**
   - host_run.sh refuses existing or nested worktree and output paths.
   - prepare_host.py:
     - reuses prepare_0134.py;
     - asserts the 3.0134 baseline (9bdc226a);
     - registers exactly the 5 Phase3_0134 modules;
     - copies the candidates as a detached Phase3_0135;
     - does not touch the canonical registry.
   - Nothing outside the external worktree is modified.
4. **Kernel content of the Kirchhoff bridge.**
   - `p3en_projected_branch_balance`: for EVERY edge e, C(PX)(e) = sum over the selected children c of
     C(PX)(F_c e). Since S_c* eta_f = eta_(G f) on label-c edges, this is exactly
     sum_(c<m) S_c* P = P, i.e. T_m P_(z,m) = 0, on the coordinate level.
   - I had expected a rank-one defect at the sector root. The kernel statement shows there is none: the root's
     input edge is part of the sector range and carries the flow.
   - The extension to the completion (adjoints, closure) is still analytic.
5. **Analytic claims, checked independently:**
   - **S2 (no common state with chi_k and omega_q, k finite).** Correct. Choose m >= max(q, k+2); then phi(P) = 1.
     Gauge invariance gives phi(S_c) = 0. The orthogonal ranges force phi(S_c S_d*) = 0 for c or d >= q.
     Hence phi(T*T) = 1 + 1 = 2, but phi(T*T) = phi(P T*T P) = 0.
   - The argument survives even if T P were only compact: phi kills K(H), because chi_k does. Moreover, EVERY
     extension of omega_q kills K(H). Proof: decompose phi = t psi + (1-t) sigma with psi normal. Then the
     diagonal of psi is bounded by q^(-n)/t on the word partition, and is 0 off the first q labels, so t = 0.
   - **S3 (chi_- compatible with omega_q, plus any phase).** The construction is plausible:
     - take side edges whose base recedes into the ancestor direction;
     - average over uniform label histories, which gives the moments q^(-|mu|) and phi(S_c) = 0;
     - every fixed sector is eventually missed.
     Weak-* limits exist. Correct as an analytic construction.
   - **S4 bound phi(P_(z,m)) <= (m-1)/(m+1).** Correct; I re-derived it.
     - From T_m P = 0 we get ran P inside ker(L_m* - m^(-1/2)) = E.
     - Isometric parametrisation: w -> sqrt(1-l^2) (1 - l L)^(-1) w with w in ker L*, giving
       R = (1-l^2)(1 - lL)^(-1) D (1 - l L*)^(-1).
     - Gauge invariance kills the off-diagonal terms, and phi(L^n D L*^n) = m^(-n)(1 - 1/m).
     - Summing gives (1-1/m)^2 / (1 - 1/m^2) = (m-1)/(m+1).
     - The derivation also works if T P is only compact: split P = P_0 + finite rank, with P_0 <= R.
   - **S5 (C*(U, S) = C(S^1) (x) O_q; W*(S) = L^inf(S^1) (x) B(l2(W')) with centre W*(U)).** Correct.
     - The isometry of the section map follows from faithfulness of every pi_lambda (O_q simple).
     - Q_spine = s-lim S_0^n S_0^*n is the spine-edge projection; U Q = S_0 Q; and
       U = strong sum over mu in W' of S_mu S_0 Q S_mu*.
     This improves my statement ("U is in the commutant") to "U is in the algebra and central".
   - **S6.** id (x) gamma gives KMS states mu (x) omega_q at beta = log q. Correct. My obstruction was stated only
     for the height flow, and your restriction of its scope is right.
6. **One additional structural remark (interpretation, exact arithmetic in the notebook).**
   - A uniform unit Kirchhoff flow (amplitude m^(-n) at depth n) has energy-normalised word weights m^(-2k).
     The KMS weights are q^(-k).
   - Kirchhoff splits AMPLITUDES linearly; the energy pairing SQUARES them. The KMS state splits WEIGHTS
     linearly.
   - This linear-versus-quadratic mismatch is the mechanism behind S2 and S4. It connects directly to the
     Born-type |amplitude|^2 weights of the 3.0130-3.0131 resolution thread. Worth a sentence in
     RESEARCH_FINDINGS; no claim beyond the computation.
7. **Correction of a possible misreading of my earlier synthesis.** Sector projectors are flow (reminimisation)
   projectors, not edge-coordinate projectors. The height grading W_t is diagonal in edges but does NOT fix A,
   because Kirchhoff links edges of adjacent heights. Any future KMS analysis on D must account for
   alpha_t(A) /= A.

## EVIDENCE

- **Integration of Phase3_0134 in the external worktree:**
  - INCREMENTAL FAIL-CLOSED PASS: 5 modules, 148 constants (axiom-free 125, propext 23, Quot.sound 23).
  - HOST GUARD PASS 148/21.
  - Premise coverage 21; T/V coverage 21; scoped T/V {N 22, T 460, V 800}.
  - Worktree baseline: `HOST_BASELINE_3.0135_RESEARCH.json` sha256 `f75aa60eae026de603c26498df81f0d4e597ea3c3c9a3935ef26d8cb4f6a4915`.
    It is a research baseline; the canonical registry is not promoted.
- **Detached Phase3_0135:** HOST GUARD PASS 49/16; 0 warnings, 0 errors, no sorry. Profiles:
  - axiom-free (5): p3em_child_edge_disjoint, p3emHost_height_translate, p3emHost_child_degree,
    p3emHost_translate_degree, p3en_side_normal;
  - `[propext]` (6): p3em_parent_child, p3em_child_parent, p3em_child_edge_injective, p3em_child_edge_range,
    p3emHost_translate_child, p3en_seed_child;
  - `[propext, Quot.sound]` (5): p3em_child_pair, p3em_child_cross_pair, p3en_projected_branch_balance,
    p3en_child_sum_unit, p3en_child_sum_pair.
- **Status:** `HOST_STATUS_3.0135_RESEARCH.tsv` has 37 rows:
  - 21 Phase3_0134 rows with status host_worktree_integriert_registry_pending; profiles re-read and unchanged;
  - 16 Phase3_0135 rows isoliert_kernelgeprueft.
  - No duplicates, no bad profiles.
- **EXACT_CHECK 3.0135:** byte-identical rerun. Its own LIMIT line is honest: counts and rational identities only.

## COUNTERCHECK

**Mutations** (line-preserving; compiled against the delta oleans):

| Tag | Declaration | Mutation | Result |
|---|---|---|---|
| W1 | p3en_projected_branch_balance | balance for unprojected X | rejected (1) |
| W2 | p3en_child_sum_unit | child shift not undone | rejected (3) |
| W3 | p3en_seed_child | seed child one spine step ahead | rejected (1) |
| W4 | p3en_side_normal | word length off by one | rejected (2) |
| P1/P2 | BranchingBalance / BranchingNormalForm | unchanged | accepted |

All four mutated statements are false. A rejection is not a counterexample.

**Controls suite (chain/cv/adversarial/classical): not rerun.** The canonical 3.0134 tree is unchanged and was
fully controlled in the 3.0134 round. This staging lives only in an external worktree. Run the full suite again
when Phase3_0135 is staged canonically.

**Notebook** `Phase3_0135_countercheck.ipynb`: exact fractions for the flow-versus-KMS word weights, the
(m-1)/(m+1) bound for m = 2, 3, 4, 8, and phi(T*T) = 2.

## HOST STATUS

- Phase3_0134 (21): host-worktree integrated; canonical registry and graph promotion pending.
- Phase3_0135 (16): isoliert_kernelgeprueft (research staging).
- No host test this round.

## OPEN ITEMS

1. Canonical 3.0135 round: promote Phase3_0134, stage Phase3_0135 in the release, then run the full controls suite.
2. Lift `p3en_child_sum_pair` to the completion (S_c as an isometry, plus its adjoint). Then derive T_m P = 0 as an
   operator identity from `p3en_projected_branch_balance`.
3. Uniqueness of the normal form, to complete H_q = l2(Z) (x) l2(W'). Existence is covered by p3en_seed_child and
   p3en_side_normal.
4. Add the linear/quadratic splitting remark (finding 6) to the Born/DRP connection thread.
