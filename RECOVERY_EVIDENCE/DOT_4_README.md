# CNNA: detector-cut visibility and sharp capture capacity

On the same named global Ω Response carrier as the 180-reflection autonomous recorder, let P_L and P_R be the original full region-cut projectors, let e_L and e_R be their selected unit Haar modes, and let T be the exact three-reflection shared interaction. Write u_b = T^(-1)e_b. The native reverse word and exact cut projection give

    P_a u_b = (2/3)e_b   if a=b,
              0         if a≠b.

This is an operator-on-vector statement for the full cuts, not an inference from just a scalar detector read. The kernel checks it via the exact integer-scaled five-mode identity for this particular input.

Define v_b = u_b - (2/3)e_b. These are dark to both original full cuts and their native Gram matrix is (5/9) I. For any global state x dark to both cuts, without a finite-span hypothesis, the first matched-mouth coefficients of the 180-step recorder are the pairings with v_b up to harmless signs. Bessel's inequality here follows from a finite squared residual on the native carrier. The sum of the two first recorded weights is bounded by (5/9) of the incident energy, and v_L and v_R attain the bound. This is a result for the two recorded modes, not a claim about all other energy under the original regional cuts *after* interaction.

The explicit unit delayed precursor from the earlier review is dark to the forward record bank through the waiting interval. At the round just before the unit entry, it equals the one-step precursor. On the full original detector cuts at that round, it has energy 4/9 on the matching side and zero on the other. The proof identifies the precursor with the corresponding u_b up to sign on the actual carrier. The timing statement uses the prescribed sequence of Response steps, not physical time. It does not imply that the precursor is visible at the initial time for every longer delay. It also does not exclude smaller or superposed late entries from more constrained preparations.

Reproduce with `bash VERIFY_ADDENDUM.sh /path/to/compiled/CNNA/.lake/build/lib/lean /path/to/CNNA_Autonomous_Detector_180_Lean_Review.zip` under Lean 4.35.0. The dependency is the previously delivered checked 180-step source review, pinned by SHA-256. This detached check uses the compiled 3.0125 carrier and included proof bridges, not a full integration build. See AXIOM_AUDIT.log. No Mathlib, classical choice, or event law is added.
