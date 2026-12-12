# Claude host review, Phase 3.0113

Toolchain leanprover/lean4:v4.35.0. Input archive CNNA_Phase_3_0113_FullProject.zip
sha256 be96f6e1f3ea684ef3ea7301619be4fe209b48e745eca786b8a98dbd535601e5.

## FINDINGS

1. **Integration of the five Phase3_0112 modules: PASS.**
   - Incremental build: 2177 jobs, 0 warnings.
   - Fail-closed audit: 5 modules, 93 constants; only propext and Quot.sound.
   - All 38 public profiles are identical to HOST_STATUS_3.0112 (24/10/3/1).
   - HOST_BASELINE: 2031 modules, 0 mismatches, parent e6208f40 OK.
   - Knowledge graph growth equals my 3.0111 integration export exactly (2037 lines, 0 lost).
   - All four 3.0112 host artifacts in HOST_EVIDENCE are byte-identical to my delivery.
2. **Both Phase3_0113 modules are kernel-checked as supplied (16/16). No host correction was needed; no patch this round.**
   - 13 x [propext, Quot.sound]; 2 x [Quot.sound]; 1 axiom-free (p3dkReadEcho).
   - 0 warnings, 0 errors.
   - p3dk_fixed_arity_echo_trivial was checked from the new source, not from my old test log.
3. **The general fixed-arity word theorem is now kernel-checked.**
   - `p3dk_fixed_arity_word_involution` (induction generalised over u) and `p3dk_fixed_arity_word_commute`: every primitive sector word of one arity is an involution, and any two such words commute.
   - This is the general form of my J1.
4. **RankReadout gives the exact scalar readout of generated rank reflections on (a, b, m) and composes it through the 16-letter commutator.**
   - It does not contain the axis polynomial or any norm inequality. Those remain analytic and EXACT_CHECK-level.
5. **CLEAN_VERIFY ran to completion on this host: 13/13 PASS, on the input and after all validators.**
   - Original knowledge-chain validator: 104 links; N 31967, T 341648, V 724080.

## EVIDENCE

- Fail-closed audit controls, all rejected:
  - injections: Classical.choice, sorryAx, foreign axiom, ofReduceBool, trustCompiler;
  - Quot-only line plus sorryAx, and Quot-only line plus Classical.choice;
  - axiom-free line plus Classical.choice;
  - injected warning, dropped line, dropped module, extra declaration.
  - The positive control passes.
- Real-log controls, all rejected: a real sorry-compiled RankReadout, W1, W3 and W5.
- Mutations (module copies, original proofs):
  - W1–W5 rejected; all are false statements.
    - W1: word involution without the arity hypothesis.
    - W2: commutation without the second arity hypothesis.
    - W3: sign of the reflection readout.
    - W4: readout maps exchanged.
    - W5: echo trivial without idempotence of Y.
  - W6 (true, commutation sides exchanged) is also rejected, by proof shape. A rejection is not a counterexample.
  - P1–P2 unchanged modules pass.
- Classical branch: PASS, 6 profiles; sorry and foreign-axiom injections rejected.
- Chain / CLEAN_VERIFY negative controls:
  - Pattern as in previous rounds.
  - NCG0 (3.0112 declaration) is vacuous as expected: it is not yet in the graph.
  - NCG uses p3di_no_universal_proper_record (now merged) and is rejected.
  - Adversarial prefix variants A, B and C are all rejected.
- Validators: checkpoint tests; knowledge validate (NOT_READY); R218 history and CURRENT-R218; VALIDATE_THREAD (928 anchors, 14955 relations, 272 endpoints). All PASS.
- EXACT_CHECK.py rerun without optimisations: 3048 PASS, log byte-identical.
- Guards 566/0; status lag 0.
- Census gate NOT_READY, blocker 7bd97eec81950511 unchanged.

## COUNTERCHECK (independent: sympy exact, 40-digit numerics, exact rational trace search)

**Exact symbolic identities, all confirmed:**
- C v_h = v_h.
- ||v_h||^2 = 1 - 16h^4 + 32h^6.
- The tilt delta^2 formula.
- tr C = 1 + 2 cos theta_h, with your cos theta_h.

**Uniform constant.** sup over h in (0, 1/4] of 4 delta^2/h^2 is 72.00. Your 384/5 = 76.8 is valid.

**All-n, all-prefix leakage** for inputs a, b and (a +- b)/sqrt2, up to about 3 half-turns:

| h | Observed max | Bound 4 delta^2 |
|---|---:|---:|
| 1/8 | 0.746 | 0.995 |
| 1/16 | 0.254 | 0.273 |
| 1/32 | 0.0686 | 0.0698 |
| 1/64 | 0.01747 | 0.01754 |

The bound is essentially SHARP over long times.

**Transfer.** Your lower bounds (0.73985, 0.93094, 0.98250, 0.99561) hold. Best observed values: 0.99991, 0.99985, 0.999991, 0.999999.

**Trace obstruction.**
- The target denominator is exactly 2^(12s-14) for s = 2..64.
- t_k has denominator 2^(2k-1).
- An exhaustive exact trace search over all divisor pairs gives exactly one hit: (s, k, n) = (2, 1, 10). Confirmed.

**Prefix-gap criterion.**
- It holds; the key step is the equal-rank symmetry ||E W (I-E)|| = ||(I-E) W E|| for unitary W.
- Checked on 20000 random orthogonal cases: symmetry to 8e-16, and no violation of ||(I-E)SE|| <= l_{j-1} + l_j.
- For Dot's 7/16 this gives max l^2 >= 7/64.

## OWN CONSTRUCTIVE CONTRIBUTIONS (not kernel claims)

- **K1. Correction of my own 3.0112 J3.**
  - My "about 36h^2" leakage constant was observed only up to the transfer horizon n_h.
  - Over all n the sup approaches 4 delta^2, about 72h^2, so your uniform bound is essentially attained.
  - J3's suggested 16x tightening does not hold uniformly in n. Please disregard it.
- **K2. Possible strengthening of the trace obstruction: a rank criterion.**
  - C - I has rank exactly 2: C is the identity on span{a,b,m}^perp and fixes v_h.
  - A dihedral word (R_P R_Q)^n acts as a rotation by n phi on EVERY lambda_k-angle plane of the pair. Each such plane has infinite order, since t_k is non-integral.
  - Hence if the lambda_k eigenspace of the angle operator P_a Q_d P_a has dimension >= 2 (two or more rotation planes), (R_P R_Q)^n - I has rank >= 4 for n != 0. Exact representation is then excluded for EVERY s, including the trace match s=2.
  - r249_annihilating_polynomial shows a single nontrivial angle; the open question is only its multiplicity.
  - Heuristic: the multiplicity equals the dimension of balanced amplitudes at the base, i.e. arity(base) - 1. If so, the binary base gives multiplicity 1, and your trace test is then the exact necessary condition. Ternary or higher bases would be excluded outright by rank.
  - Suggested check: the dimension of the lambda-eigenspace from R249_AncestorSpectrum (eta and eval vectors).
- **K3. Interpretation.** Your uniform result is a genuine "persistent bounded coherent unit".
  - The exactly invariant object is the tilted plane perp to v_h.
  - The local carrier E is approximate up to the sharp 4 delta^2.
  - This agrees with my 3.0111 H2: exact records are planes in the commutant of the applied operations; the local description is a controlled approximation of one.

## HOST STATUS

| Set | Declarations | Status |
|---|---:|---|
| Phase3_0112 | 38 | productive integrated (DEFAULT) |
| Phase3_0113 | 16 | isolated kernel-checked (no correction) |
| TOP_DOWN/ClassicDischarge | 6 | separate |

HOST_BASELINE_3.0113 = integrated baseline (2031 modules). Gate NOT_READY, blocker 7bd97eec81950511.

## OPEN ITEMS

1. Integrate the two Phase3_0113 modules against HOST_BASELINE_3.0113 (16 profiles). No patch is needed.
2. Determine the multiplicity of the lambda_k angle mode for crossed anchors (K2). It decides whether the s=2 trace match can survive.
3. Formalise the fixed axis C v_h = v_h via the RankReadout triple map (polynomial identity in h). Then the uniform leakage bound via the tilt.
4. Investigate the extended residual cells (larger E, internal degrees of freedom), as you propose. Identify the unit from the dynamics, not by prescription.
5. Keep distinct: uniform bounded coherence versus relaxation; trace equality versus operator equality; free algebra versus primitive words.
