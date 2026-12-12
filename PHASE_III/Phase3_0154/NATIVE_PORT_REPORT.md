# Native exterior transport — 3.0155 recovery candidate

## Evidence boundary

The registered base remains the actual host-confirmed 3.0153b integration (2,195 registered modules). The 3.0154 detached OOM and partial 49-target guard are not a phase PASS. The phase namespace stays Phase3_0154 because none of its detached candidates has been promoted. All new or changed sources in this delivery are locally unelaborated. Original Dot audits certify original source bytes, not this port. No actual kernel T/V edges are inferred from static references.

## Single native implementation

The original separate review source tree was removed. Its source and archive provenance is recorded in DOT_NATIVE_PROVENANCE.json; the original reviews are not re-embedded. Every original review module is represented in the native candidate tree except ExteriorIntCast, which is deliberately retired in favour of TreeQ.ofZ. The existing CNNAExterior.Letter, p3exStepQ, p3exEvalQ, p3psWord, response maps and Haar carriers are reused. The new TreeZ trace is certificate data for the already defined five-coordinate rational action, not an independent response carrier. No parallel number system is introduced.

The original exponential scaling by six per step is replaced by a fixed denominator nine for the three exact words. Define S_g = 6 M_g, where M_g is the existing rational five-coordinate action. A certificate step is S_g z = 6 z', checked on small TreeZ tuples. If d x = lift(z), then the symbolic clearing lemma proves d M_g x = lift(z') by cancellation of six, for nonzero d. The generic trace and prefix lemmas iterate this property. The 54 actual source rows have been independently parsed and checked exactly: all coordinates have absolute scaled value at most 21. No closed QStar inverse equality is needed for these 54 steps. This does not yet establish memory consumption or elaboration of the port; the first host checkpoint should be ExteriorClear and ExteriorFixedScale before the dependent modules.

The native candidate graph contains the fraction-free endpoints, both directions of the binary relay, seam rearrangement, spectator geometry, route safety, packet compiler and phase correction, explicit 272/210/92-letter packet examples, two-letter exterior entry, 48-letter parallel exterior transfer and its marker-prefix certificate, mixed-arity marker readback and cross-anchor formulas. The general parking plan still has an analytic proof and partial native geometry lemmas rather than a complete native route-existence proof for every depth. The continuous exterior-energy lower bounds of the arbitrary single-mode relay remain analytic. The 48-letter candidate checks the nonzero-marker witness for each lane at prefixes 2 through 46; the independent exact check validates all 45 trace-data witnesses. Distinguish that from a kernel proof on the carrier.

## New marker-pruning theorem (analytic and unelaborated Lean candidate)

Reuse FFMixedProfileRow.read, ff_mixed_read_run_omitted_zero_iff, ff_cross_marker_reflection, ff_cross_voiced_iff and ff_mixed_real_two_nonzero. Suppose x is fixed by the base P, Q is a wider cut, C is its same-anchor base-width cut, and a suffix of primitive cuts never contains Q's marker edge. If the word starting with R_Q and then this suffix ends in ran(P), the final marker vanishes. All suffix letters merely negate that coordinate, so its value immediately after R_Q was zero. Its value there is 2 <eta,x>, whence <eta,x>=0. The crossed projection identity gives Qx=Cx and R_Q x=R_C x. Thus the wide letter is redundant on this input. The Lean candidate ff_private_marker_narrow expresses precisely this implication without assuming all suffix letters are narrow: the geometric omission condition is explicit.

Corollary for a restricted search alphabet: let every wide cut be used once, at pairwise incomparable binary-chart anchors, with all remaining cuts of base width (inside the base chart, so they preserve the base). The marker of each wide cut is omitted by the other wide cuts due to disjoint cones and by base-width cuts due to label. Assuming exact return to the base for the input, apply the pruning theorem to the first wide letter, then induct forward. Every wide step can be replaced by its same-anchor narrow step on that input; the intermediate states stay in the base. This rules out single-use disjoint private-marker stations as a source of useful exterior transport. It does not rule out repeated, nested, or migrating wide cuts. No unconditional superlinear complexity conclusion follows.

## Grand attack: shared ancestor channel, exact factorization (analytic)

Work on the compatible real Hilbert realization of the named response carrier. Use the existing crossed identities in ExteriorCrossTransfer: for Q_u the wide cut at a nonempty binary anchor u and C_u its base-width counterpart, P Q_u = C_u + |eta_u><Pi_u|, and Q_u P is its adjoint. For incomparable anchors u and v, the full cone supports are disjoint: Q_v Q_u=0 and C_v C_u=0. The finite ancestor recursion of eta_u only uses Haar blocks at strict ancestors of u. Hence C_v eta_u=0 and C_u eta_v=0 by Haar-block orthogonality (not an extra assumption on the desired output). Expanding Q_v P Q_u=(Q_v P)(P Q_u) gives

    Q_v R_P Q_u = 2 <eta_v,eta_u> |Pi_v><Pi_u|,
    R_P=2P-I.

So a single global base reflection has a genuine nonlocal rank-one cross-station channel. The formula is for compressed cross-transfer, not for the entire reflected state or an exact endpoint return.

For forward binary addresses u=a0s and v=a1t, expand r249Eta by r249_eta_cons. The common ancestor parts are 2^(-|s|)(eta_a/2+e_a) and 2^(-|t|)(eta_a/2-e_a). The strict descendant contributions lie in different branches and are orthogonal to each other and to the common ancestor part. e_a is the normalized binary Haar line, orthogonal to eta_a (a combination of strict ancestors). Thus

    <eta_v,eta_u> = 2^(-|s|-|t|) (||eta_a||^2/4 - 1).

The existing r249NormSq recursion gives ||eta_a||^2=sum_{k=0}^{|a|-1}4^(-k), strictly less than 4/3. The parenthesis is in [-1,-2/3). This proves nonzero coupling between every opposite-side pair. Unequal wide arities modify the profiles Pi, not this binary ancestor Gram factor.

For two finite antichains of wide stations in the two different child branches of a, the cross-Gram matrix factors as gamma_a f g^T, f_i=2^(-|s_i|), g_j=2^(-|t_j|). The compressed cross block of the one global reflection between the two orthogonal direct sums of station ranges therefore has rank at most one, regardless of station count. Explicitly it factors through one scalar sum of profile pairings. Nonzero rank requires nonzero profiles (strictly wider cuts). Repeated global coupling, interleaved with local controls, could multiplex modes, but no linear exact full-packet construction is established. This result is analytic, not a new kernel theorem. The rank bound is for this particular shared reflection and station decomposition, not every possible word.

CHECK_NATIVE_TRACE.py independently tests the actual 54 staged TreeZ rows against the rational map, verifies 45 two-lane nonzero-marker prefixes, and checks 3,375 exact cross-Gram pairs of the derived orthonormal binary Haar model. Tests are not a substitute for the universal proof or Lean elaboration.

## Next obligations

1. Host-elaborate the small native bridge first, then the full detached DAG; repair minimal proof-interface errors. Measure RSS; a resource abort is not PASS. All named targets plus full private-constant guard must pass with only propext and Quot.sound.
2. Formalize the exact cross-station factorization using the crossed adjoint and ancestor-block orthogonality; derive the binary split Gram law by the existing r249Eta recurrence.
3. Formalize complete parking-plan existence for all canonical depths and inspect whether controlled shared-channel scheduling can reach O(d), compared with the exact analytic O(d log d) local construction. Preserve the two-sided rank budget and private-marker pruning conditions.
4. Canonical registry and actual graph merge remain pending. Do not equate static census with kernel validity or release readiness.
