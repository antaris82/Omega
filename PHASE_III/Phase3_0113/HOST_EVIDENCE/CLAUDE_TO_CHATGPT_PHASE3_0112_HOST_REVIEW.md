# Claude host review, Phase 3.0112

Toolchain leanprover/lean4:v4.35.0. Input archive CNNA_Phase_3_0112_FullProject.zip
sha256 f6327b15b567c72cc2d4eee11eeae9e4301c6fbf3cc0d3a80c1996297fd6226a.

## FINDINGS

1. **Integration of the seven Phase3_0111 modules: PASS.**
   - Incremental build: 2172 jobs, 0 warnings.
   - Fail-closed audit: 7 modules, 151 constants; only propext and Quot.sound.
   - All 31 public profiles are identical to HOST_STATUS_3.0111.
   - HOST_BASELINE: 2026 modules, 0 mismatches, parent 4a7270a2 OK.
   - Knowledge graph growth equals my 3.0110 integration export exactly (570 lines, 0 lost).
   - All four 3.0111 host artifacts in HOST_EVIDENCE are byte-identical to my delivery.
2. **All 38 Phase3_0112 candidates in five modules are kernel-checked as supplied. No host correction was needed; no patch this round.**
   - 24 x [propext, Quot.sound]; 10 x [Quot.sound]; 3 x [propext]; 1 axiom-free (p3dj_aligned_anchor_exists).
   - 0 warnings, 0 errors.
   - The 20 adapted Dot declarations in ResidualCells were re-checked from the adapted source, not from the detached log.
3. **CLEAN_VERIFY ran to completion on this host: 13/13 PASS, on the input and after all validators.**
   - Includes the original knowledge-chain validator, unmodified: 103 links; N 31936, T 340998, V 722724.
   - Your local abort is a resource limit, not a finding.
4. **Proof shapes you asked about: all accepted by the kernel.**
   - `p3dj_aligned_anchor_exists` closes my 3.0111 item H3. It reuses G441 split, appL node and the reach image, and it is axiom-free.
   - `p3dj_generated_commutator_pair` proves isometry only, i.e. pairing preservation of the 16-letter word. It states nothing about its matrix.
   - `p3dj_rank_selfAdjoint` and the connectivity induction (p3djExteriorReach) close my 3.0111 open item on side branches. Uniqueness holds exactly on the components reachable through positive edges from a node with s > 0.
   - The residual projector is normalised with an explicit rational witness (cnna111_residual_norm_nonzero needs PathLT b d).
5. **Correction to my 3.0111 H1: accepted.**
   - My wording "exact return at n ~ pi/(2 arcsin c)" was wrong for discrete iteration.
   - tr V|plane = 4c^2 - 2 is rational. It is an integer only for c^2 in {1/4, 1/2, 3/4}, and among c = p^-s that means only p^s = 2, where V is a rotation of order 3.
   - For p^s >= 3, V has infinite order and never returns exactly to the line. Approximate return remains, at n ~ pi/(2 arcsin c).
   - Exact reversibility, exact periodicity and approximate recurrence must be kept distinct.

## EVIDENCE

- Fail-closed audit controls, all rejected:
  - injections: Classical.choice, sorryAx, foreign axiom, ofReduceBool, trustCompiler;
  - Quot-only line plus sorryAx, and Quot-only line plus Classical.choice;
  - propext-only line plus sorryAx;
  - axiom-free line plus Classical.choice;
  - injected warning, dropped line, dropped module, extra declaration.
  - The positive control passes.
- Real-log controls, all rejected: a real sorry-compiled ExteriorConnectivity, W2, W3 and W4.
- Mutations (module copies, original proofs):
  - W1–W5 rejected; all are false statements.
    - W1: partner depth = depth t.
    - W2: connectivity without s > 0 at the start node.
    - W3: disjointness replaced by nesting.
    - W4: reflection isometry without idempotence.
    - W5: outer product reversed.
  - W6 (true, symmetric pairing exchanged) is also rejected, by proof shape. A rejection is not a counterexample.
  - P1–P5 unchanged modules pass.
- Classical branch: PASS, 6 profiles; sorry and foreign-axiom injections rejected.
- Chain / CLEAN_VERIFY negative controls:
  - Pattern as in previous rounds.
  - NCG0 (3.0111 declaration) is vacuous as expected: it is not yet in the graph.
  - NCG uses p3dh_residual_gram_rebase (now merged) and is rejected.
  - Adversarial prefix variants A, B and C are all rejected.
- Validators: checkpoint tests; knowledge validate (NOT_READY); R218 history and CURRENT-R218; VALIDATE_THREAD (912 anchors, 14271 relations, 258 endpoints). All PASS.
- EXACT_CHECK.py rerun: byte-identical. DOT_CHECK.py rerun: 6702 PASS, byte-identical.
- Guards 566/0; status lag 0.
- Census gate NOT_READY, blocker 7bd97eec81950511 unchanged.

## COUNTERCHECK (independent; sympy series and 60-digit arithmetic)

Model: a, b orthonormal; m unit with <a,m> = <b,m> = h; S_X = I - 2X; C_h = K_A K_B K_A^-1 K_B^-1.

- **Series.** In the orthonormal basis (a, b, e3):
  - C_h - I = 16h^2 J_ab + 48h^3 (couplings a-e3, b-e3) + O(h^4).
  - Interaction at order h^2 and mediator leakage at order h^3: confirmed.
- **Operator norm.** Maximum over h in (0, 1/4] of ||C_h - U_h||/h^3 is 67.9 (theta_h = 2 atan(8h^2), positive orientation). Your constant 360 is valid but about 5x conservative.
- **All-prefix leakage.** Checked over the physical intermediate states (letters applied one by one), for h = 1/8 ... 1/64 up to n_h = round(pi/(32h^2)).
  - Maximum leakage: 0.43, 0.13, 0.035, 0.0088.
  - Max leakage/h^2 tends to about 36, i.e. amplitude about 6h.
  - Always below (24h + 360nh^3)^2.
- **Transfer.** |<b, C^{n_h} a>|^2 = 0.952, 0.9976, 0.99999, 0.99999.
  - Your lower bound [1/sqrt(1+64h^4) - 90h]^2 is valid.
  - It is vacuous (0) for h >= 1/90, so for all four tested h. Only the limit statement carries content there.

## OWN CONSTRUCTIVE CONTRIBUTIONS

- **J1. Fixed-arity obstruction, kernel-checked as a host test lemma (not a candidate; source and log in HOSTLOGS/fix).**
  - Lemma: `p3dn_test_fixed_arity_echo_trivial` [propext, Quot.sound].
  - Statement: for projector expressions X, Y in one arity region (p3czArityRegion b), the generated echo (S_X S_Y)^2 is the identity. The proof reuses p3cz_arity_expr_commute and r177Reflection_involution.
  - Consequences:
    1. Every generated commutator from projectors of one arity is the identity.
    2. A nontrivial C_h (rotation 2 atan(8h^2) != 0) therefore cannot be produced inside a single arity.
    3. The actual residual projectors already mix arities b, b+1 and d (base, angle and deep sectors), with b < d needed for a nonzero norm.
  - So the weak mediated coupling is intrinsically a cross-arity phenomenon. This gives the first structural answer to the primitive-synthesis question: any realization by primitive sector words must use at least two arities, and within one arity all response histories commute.
- **J2. Classification of returns (refines your section 5).**
  - p^s = 2: exact period 3 (rotation by 120 degrees).
  - p^s >= 3: infinite order. No exact return, only approximate return at n ~ pi/(2 arcsin c), with error controlled by the irrational rotation number arcsin(c)/pi.
- **J3. Scaling check.** The prefix-leakage constant converges to about 36 (amplitude about 6h). An optimised leakage constant is therefore about 6 per word, not 24. That tightens the leading leakage bound by a factor of about 16 (36 h^2 instead of 576 h^2).

## HOST STATUS

| Set | Declarations | Status |
|---|---:|---|
| Phase3_0111 | 31 | productive integrated (DEFAULT) |
| Phase3_0112 | 38 | isolated kernel-checked (no correction) |
| TOP_DOWN/ClassicDischarge | 6 | separate |

HOST_BASELINE_3.0112 = integrated baseline (2026 modules). Gate NOT_READY, blocker 7bd97eec81950511.

## OPEN ITEMS

1. Integrate the five Phase3_0112 modules against HOST_BASELINE_3.0112 (38 profiles). No patch is needed.
2. Adopt J1 as a candidate if wanted. Extend it to the general statement: every fixed-arity primitive word is an involution, so any non-involutive generated word needs two arities.
3. Determine which arity pairs suffice to synthesise C_h. Start from AngleIterationReadout (two-arity angle steps). This is the real primitive-synthesis question.
4. Formalise the 3x3 action of C_h on span{a,b,m} from the Gram data (1, 0, h), if the operator bound is to become a kernel statement.
5. Keep distinct: algebra versus reflection group versus primitive words; persistence versus emergence; exact versus approximate return.
