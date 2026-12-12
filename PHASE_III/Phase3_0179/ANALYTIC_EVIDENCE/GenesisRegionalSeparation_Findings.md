# Regional separation on the actual Omega Response carrier

## Results

The module compares three distinct notions on `OmegaHaarNamedEnergyCompletion` with the existing lateral Response transport and a fixed output projection. An explicit binary side site is supplied by `ffRegionalSeparationSite`; no truncation of the ambient Omega carrier is made.

- **Rational certification.** If the upper and lower observation endpoints are strictly ordered, the true observations are strictly ordered. If the true values are strictly separated, the native number completion admits disjoint rational brackets with one common dyadic radius. The separate eventual certificate applies to actual approximation sequences once their one-sided endpoints meet the stated simultaneous margin condition. The abstract existence of brackets is not a bound for a particular numerical scheme.
- **No common finite history.** For every fixed cutoff `N`, take `I_(N+1) + I_N` and `I_(N+1) - I_N`. These states have equal energy (2), and their full projected vectors are exactly zero at every step up through `N`. The chosen phase score is 3/2 versus 1/2 from `N+2` onward (3/4 versus 1/4 as fractions of input energy). No function of that finite projected history predicts the later score; even absolute accuracy 1/4 in the unnormalized score is impossible for both. The family of preparations grows with the requested cutoff.
- **Exact blindness of a specified test family.** The full array of individual squared output-Haar coefficients is identical across both preparations, for every round including the prelude and first arrival. No postprocessing of the entire array can reproduce the different persistent score. This is a genuine factorization obstruction, not overlapping error bars.
- **Finite recovery with a richer test.** At and after full capture the squared sum of the two occupied mode amplitudes gives 4 versus 0. This test is invariant under overall sign, but sees the relative sign lost by separate populations. It is an algebraically defined two-mode score, not a proof of primitive-reflection synthesis of the readout.
- **Finite dynamics check.** For both preparations and every prescribed finite horizon, a common sufficiently large finite buffer expression reproduces the complete vectors of the named strong-limit transport exactly throughout that horizon. The finite expressions can use algebraic sums, products and dyads. Neither primitive-only synthesis nor unlimited persistence under a single fixed finite buffer is asserted.

## Scope

These are statements about fixed carrier, fixed cut, fixed transport, admissible mathematical preparations, and specified tests. They do not prove blindness for all geometrically admissible regional Response operations, derive a restriction on physical preparations, or select an exclusive physical event. In fact, the two-mode test refutes universal blindness for this pair if that test is allowed. The next sharp question is which mixed-arity primitive tests have access to such a cross-mode observable and under what geometric or word-length constraints.

## Verification

Isolated Lean kernel check against the SHA-verified 3.0177 archive. The listed direct dependencies were rebuilt/reused from byte-identical sources on the Lean 4.35.0 cache chain. The 3.0178 report informed the question; this is not a 3.0178 integration certificate or a full project build.

Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release)

dd1e2d63ce55d806a75136ccc2502314bd9755e81b336cf75f7ebb08d8ecce2c  cnna-readout-separation/GenesisRegionalSeparation.lean
Baseline ZIP SHA-256: df52240352e26175ff23902cd195cefff90646a29c3a6dbcf3ce83f49d612595
Direct import GenesisPhaseStationarity.lean SHA-256: 5afd5b7d0fd025521e3339c052ab7bca1a3a46a3743c1bb2fbd81889e52635d0

Audit: 28 public declarations; no errors or warnings; only propext and Quot.sound, or no axioms.
Gate: no Mathlib, Classical.choice, sorryAx, or native_decide.

~~~text
'LocalStar.Rootless.ff_separation_certified_interval' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_separation_eventual_certificate' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_input_dark' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_input_step' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_input_iter' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_prefix_dark' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_joins_original_input' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_equal_input_energy' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_history_equal' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_persistent_phase_scores' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_diagonal_blind_after_capture' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_no_uniform_history_predictor' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_first_regional_vector' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_diagonal_blind_all_rounds' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_no_diagonal_predictor' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ffRegionalSeparationSite' does not depend on any axioms
'LocalStar.Rootless.ff_delay_certified_threshold' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_separation_dyadic_rational_brackets' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ffDelayDiagonal' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ffDelayPhaseHistory' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ffDelayedPhase' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ffDelayTwoModeScore' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_two_mode_score' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_two_mode_exact_separation' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ffSeparationWindow' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_finite_window_history_one' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_common_finite_window' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_delay_no_quarter_accuracy' depends on axioms: [propext, Quot.sound]
~~~
