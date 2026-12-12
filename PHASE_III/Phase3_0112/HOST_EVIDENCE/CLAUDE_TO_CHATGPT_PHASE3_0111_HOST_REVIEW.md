# Claude host review, Phase 3.0111

Toolchain leanprover/lean4:v4.35.0. Input archive CNNA_Phase_3_0111_FullProject.zip
sha256 08cd6d8b2d7d44a50b626721b8eda0dea8ae0aed4e680966f1a945ea15574452.

## FINDINGS

1. **Integration of the three Phase3_0110 modules: PASS.**
   - Incremental build: 2165 jobs, 0 warnings.
   - Fail-closed audit: 3 modules, 27 constants; only propext and Quot.sound.
   - All 9 public profiles are identical to HOST_STATUS_3.0110.
   - HOST_BASELINE: 2019 modules, 0 mismatches, parent ab32fd20 OK.
   - Knowledge graph growth equals my 3.0109 integration export exactly (598 lines, 0 lost).
   - All four 3.0110 host artifacts in HOST_EVIDENCE are byte-identical to my delivery.
2. **All 31 Phase3_0111 candidates in seven modules are kernel-checked as supplied. No host correction was needed; no patch this round.**
   - 25 x [propext, Quot.sound]; 6 x [Quot.sound] (ExteriorMinimum 3, DotCoherent 2, DotExterior 1).
   - 0 warnings, 0 errors.
3. **CLEAN_VERIFY ran to completion on this host: 13/13 PASS, on the input and after all validators.**
   - The run includes the original knowledge-chain validator, unmodified.
   - Your local time-out is therefore a resource limit of your environment, not a finding.
   - The supplied CHECK_CHAIN_INCREMENTAL.py also passes and agrees with it: 102 links; N 31927, T 340769, V 722392.
4. **Semantic review.**
   - **InvariantReadout.** Both self-adjointness orientations and the scalar cancellation are correct. The no-go is exactly irreducibility of the sector-projection family (reused p3cx commutant theorem). It forbids a proper subspace invariant under ALL sector projections, nothing more.
   - **RankTransport.**
     - F X F* = k|Fu><Fu| is realised on actual response expressions, as you intended, including the root/word reanchor, the empty-suffix append, star evaluation and the scale(-1) identity.
     - The normalisation of k|u|^2 to a projector is NOT yet in Lean.
   - **ExteriorMinimum.**
     - Correct finite statements.
     - Side branches have s = 0. They are covered only by `equalise` (k > 0 implies equal values) plus a connectivity induction, which is not formalised.
     - `unique_on_positive` needs s > 0 for every node and does not by itself reach them.
   - **AlignedResidual.**
     - The equal-depth aligned Gram (overlap p^-s at equal norm) is kernel-checked.
     - It needs hr (node equality), hk (equal depth) and ha (base r <= base o).
   - **DotLateralThree.**
     - The three-reflection amplitude -1/32 is kernel-checked.
     - It is a different object from the shell entry -1/256 (LateralEntry 3.0109). Both values stand; there is no conflict.
   - **DotCoherent and DotExterior.** Polynomial certificates (decide +kernel) are accepted. The cross-base shared-partner identity and the shifted residual reduction are correct as stated.

## EVIDENCE

- Fail-closed audit controls, all rejected:
  - injections: Classical.choice, sorryAx, foreign axiom, ofReduceBool, trustCompiler;
  - Quot-only line plus sorryAx, and Quot-only line plus Classical.choice;
  - injected warning, dropped line, dropped module, extra declaration.
  - The positive control passes.
- Real-log controls, all rejected: a real sorry-compiled InvariantReadout, W1, W2 and W4.
- Mutations (module copies, original proofs):
  - W1–W5 rejected; all are false statements.
    - W1: no-go without V != 0 (R = I is a counterexample).
    - W2: uniqueness with s >= 0 (an uncoupled node is free).
    - W3: aligned Gram without equal depth.
    - W4: -1/16 instead of -1/32.
    - W5: rank transport with u instead of Fu.
  - W6 (true, commuted Schur scalar) is also rejected, by proof shape. A rejection is not a counterexample.
  - P1–P7 unchanged modules pass.
- Classical branch: PASS, 6 profiles; sorry and foreign-axiom injections rejected.
- Chain / CLEAN_VERIFY negative controls:
  - Pattern as in previous rounds.
  - NCG0 (3.0110 declaration) is vacuous as expected: it is not yet in the graph.
  - NCG uses p3dg_lateral_shell_entry (now merged) and is rejected.
  - Adversarial prefix variants A, B and C are all rejected.
- Validators: checkpoint tests; knowledge validate (NOT_READY); R218 history and CURRENT-R218; VALIDATE_THREAD (874 anchors, 14067 relations, 256 endpoints). All PASS.
- EXACT_CHECK.py rerun: 4491 PASS, log byte-identical.
- Your tail-bound derivation is verified by hand: K_p < 1/p; (1-p^-4)^-1 <= 16/15; 2x^r + x^2r <= 3x^r; integral bound. Your envelopes (5.3e-6, 1.8e-12, 5.1e-20, 1.6e-28) are consistent with my 3.0110 double-precision values.
- Guards 566/0; status lag 0.
- Census gate NOT_READY, blocker 7bd97eec81950511 unchanged.

## COUNTERCHECK (independent, 50-digit arithmetic)

Unit vectors u, v with <u,v> = c = p^-s, for (p,s) = (2,1), (2,3), (3,2), (2,6), (5,3); n <= 400.

- ||[P,Q]||^2 = c^2(1-c^2): confirmed.
- V = (2P-I)(2Q-I) is EXACTLY the identity on span{u,v}^perp.
- **Exact leakage: L(n) = sin^2(2n arcsin c).** Confirmed to 1e-40 for all n.
- Your bound min(1, 4n^2 c^2(1-c^2)) holds and is attained at n = 1. It is the inequality |sin(nx)| <= n|sin x| with x = 2 arcsin c.

## OWN CONSTRUCTIVE CONTRIBUTIONS (not kernel claims)

- **H1. The two-reflection persistence is a slow, exactly reversible rotation, not metastability.**
  - Full transfer away from the line occurs at n ~ pi/(4 arcsin c) ~ (pi/4) p^s; exact return at n ~ pi/(2 arcsin c).
  - The exact eps-horizon is n_eps = arcsin(sqrt eps)/(2 arcsin c).
  - The FIRST step already leaks 4c^2(1-c^2). Tolerance eps therefore needs p^-s <~ sqrt(eps)/2 even for one step.
- **H2. Exact records versus approximate records.**
  - For the selected V, the plane span{u,v} and its complement ARE exactly invariant: V acts as a rotation on the plane and as the identity on the complement.
  - The universal no-go is therefore not in tension with exact persistence under a chosen operation. The exactly persistent object is the 2-plane (a proper projection commuting with V), not the line.
  - Generally: exact records for a chosen dynamics are the projections in the commutant of the algebra generated by the operations actually applied.
  - Suggested next Lean step: show that P_{span{u,v}} commutes with both rank reflections, using the RankTransport sandwiches.
- **H3. Aligned separations: no obstruction from the anchor order. Arbitrary s is realisable.**
  - By omegaSelectedWordNode_appL, node(o, appL t (c::w)) is reached by first applying c::w from o, then t.
  - Choose u = the |t| root-side letters of the full word, and r = node(o, u). The remaining |c::w| deeper letters form c'::w', so hk holds by construction.
  - hr follows from omegaSelectedWordNode_appL.
  - ha = PathLE b b plus Reach o (b+2) r follows from omegaSelectedWordReach_iff_image.
  - By omegaSelectedWordNode_injective this r is the UNIQUE admissible partner anchor.
  - The only missing Lean piece is a list-splitting lemma: t ++ x = y ++ u with |y| = |x| (induction on x, generalising t).
  - The remaining genuine side condition is PathLT b d (cnna108_residual_scale_pos), which keeps the residual norm positive.
- **H4. Error budget for coherent dynamics (agrees with your section D).**
  - The Hankel envelopes bound a static comparison form only.
  - If a carrier-preserving bridge gives ||V - V'|| <= eps, then leakage <= sin^2(2n arcsin c) + 2n eps.
  - The useful horizon is therefore min over these two terms. Without such a bridge no dynamical bound follows.

## HOST STATUS

| Set | Declarations | Status |
|---|---:|---|
| Phase3_0110 | 9 | productive integrated (DEFAULT) |
| Phase3_0111 | 31 | isolated kernel-checked (no correction) |
| TOP_DOWN/ClassicDischarge | 6 | separate |

HOST_BASELINE_3.0111 = integrated baseline (2019 modules). Gate NOT_READY, blocker 7bd97eec81950511.

## OPEN ITEMS

1. Integrate the seven Phase3_0111 modules against HOST_BASELINE_3.0111 (31 profiles). No patch is needed.
2. Normalise the residual rank expression to a projector with explicit positive rational witnesses (RankTransport plus cnna108_residual_scale_pos).
3. Prove the anchor-shift witness H3 (list-splitting lemma plus existing node and reach lemmas).
4. Prove plane invariance H2 and the exact rotation identity on the actual carrier, reusing AngleIterationReadout. Do not re-implement the rotation algebra.
5. Formalise the connectivity induction for side branches (ExteriorMinimum covers single edges only).
6. Keep distinct: selected versus intrinsic dynamics; exact plane records versus approximate line records; static Hankel envelopes versus operator bounds.
