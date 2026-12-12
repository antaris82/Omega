# CNNA 3.0161: first mass and translation test

**Status:** isolated Lean 4.35.0 checks against the canonical 3.0161 StoredPhase archive (SHA-256 `d60de43471f4f569cabbc4edfa7807215c9a744c7575e180bd3a96fa95d43e6e`). This is not a new release, a full Lake build, or a mass derivation. No changes were made to the archive. Place the two modules under `PHASE_III/Phase3_0161`. Rebuild their imports and check each with `lake env lean --root=PHASE_III PHASE_III/Phase3_0161/NAME.lean` in a host integration checkout. The detached run compiled missing dependencies in a temporary overlay over the available 3.0125 foundational cache. All 21 exported audit entries use only `propext` and/or `Quot.sound`.

## Actual named Ω Response

1. A linear energy-pair isometry that acts on every finite-arity cut by the stipulated longitudinal anchor translation is the canonical transport times a scalar with square one. Two such operations commute but factor through their summed longitudinal displacement and an overall scalar. Classification is limited to this covariance class, not all possible actions on Ω.
2. The two-coordinate coefficient map reads `[c]` and `[c,c]` on the existing position component of `R186DiracCore 2` and places them into the actual normalized binary Haar modes at parent words `[]` and `[c]`. The negative wave-generator square maps to the native two-rate operator on that chart. The global longitudinal transport takes the first of these modes to the second; the rates are exactly 1 and 2. Thus the commutator has matrix entry 1 between those unit modes. Any extension agreeing on these two vectors fails to commute with that global transport. The general anchored Haar rate scales by the arity per additional level. This does not identify the entire wave carrier with the named Ω completion and does not exclude other dynamics or re-normalized limits.
3. For the actual side creator at the child on the chosen spine, the first mode is annihilated while the second yields a unit-energy image. The side creator and the global shift do not commute. An anchored side partial operation is not a global spatial translation.

## Boost criterion and scope

The separate criterion module assumes the light-cone covariance equations for two operators on the named carrier. Reciprocal factors make their ordered product boost invariant. Distinct factors make the product zero if the two operators are proportional. No specific boost or spacetime representation is asserted here. For a relativistic interpretation one would still need commuting translation generators on a common invariant domain, and the relevant positive spectral sector.

Analytical check, separate from the Lean audit: if a boost is unitary for the positive carrier norm, it cannot conjugate a nonzero bounded operator to a non-unit positive scalar times itself (take the norm on each side). A bounded finite-step surrogate is therefore not an exact nontrivial covariant translation generator in such a representation. This leaves an unbounded or controlled scaling-limit route open.

**Next test:** seek a completed, invertible transverse operation built from the existing side operators, and test its commutation with the longitudinal shift. Separately test a change of boundary normalization and a controlled limit of wave dynamics; merely setting the anchored depth rates equal is not a mass construction.
