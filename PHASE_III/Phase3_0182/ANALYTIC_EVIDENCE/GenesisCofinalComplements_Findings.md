# CNNA: Cofinal complement observations

The uniform stability theorem for injective **pairs** does not extend to an infinite list of nested cuts with finite access or summable readout weights.

Fix any admissible arity (at least two), and use the actual forward spine cuts a_n at height +n. The arity remains fixed for the test but the carrier remains the full global Ω-Response carrier. Write P_n for the native sector projection and Q_n = I − P_n.

## Kernel-checked on the actual carrier

1. The P_n form a decreasing sequence. For every named state and dyadic tolerance there is a cut depth after which the visible energies E(P_n x) are all below that tolerance. The input is the established finite-edge density and spine tail bound, not an assumption that all states have finite support. Consequently the entire family x ↦ (Q_n x)_n is injective. In fact Q_n x tends to x in energy norm.
2. At every depth m there is an explicit unit regional root Haar contrast e_m, rebased to the global carrier. It is fixed by P_m and killed by P_(m+1). Exactly:
   - n ≤ m: Q_n e_m = 0.
   - n > m: Q_n e_m = e_m.
3. For each finite depth budget m, the two orthogonal unit states e_m and e_(m+1) produce identical full complement vectors through m. The very next cut reads one state at full energy and the other at zero. Thus no finite prefix, or finite subset of this sequence, reconstructs all states, even if each selected vector is read exactly.

## Analytic weighted consequence

For positive summable weights w_n, measure the squared readout size by Σ_n w_n E(Q_n x). The full weighted family is still injective. Its value on the unit state e_m is exactly Σ_(n>m) w_n, so its lower reconstruction bound is zero. For w_n = 2^(−n−1), the value is 2^(−m−1). The integer-indexed state profile is kernel-checked; the summable-series inference is analytic. In contrast, the supremum-of-readout-energies across the family equals E(x), by pointwise convergence and contractivity. The instability depends on how the available readouts are budgeted, not on a near-parallel angle between two cuts.

No physical time, dynamical law, or event-selection criterion is inferred. The family uses full complement vectors and does not claim that a finite primitive reflection word can implement a chosen observation budget.

## Validation

15 public declarations checked with Lean 4.35.0 against the SHA-verified 3.0177 archive. The targeted project build reused 1029 modules with byte-matching source and rebuilt 16 modules; the new isolated module and its axiom audit passed. Public profiles are axiom-free or depend only on propext and Quot.sound. No full build or 3.0180 integration is claimed.
