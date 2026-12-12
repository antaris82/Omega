# A persistent phase record and soft modes of the same Ω response operation

## Actual carrier and write operation

On CNNA 3.0174, use the actual named completed Ω response carrier and the lateral bilateral limit U of Phase3_0172.GenesisLateralNamed. The construction lives on the full carrier; no arity truncation or resetting dynamics is introduced. U is an admitted strong-limit response operation, not a single finite primitive reflection word. The test works at any valid FFLateralSite with separate input and output cuts. The stock whole-output invariance theorem from the host-patched Phase3_0173.GenesisLateralCaptureLaws was rebuilt.

Write i_j for actual inlet modes and o_j for actual outlet modes, with orthonormality within each arm and distinct arms. U acts by

    i_(j+1) → i_j,    i_0 → o_0,    o_j → o_(j+1).

Choose x_t=i_1+t i_0. Its initial projection onto the same fixed output cut P is exactly zero for any t. At round 2+n the global state is exactly o_n+t o_(n+1), lies wholly in the output cut, and has zero inlet projection. It has not been projected during evolution. For t=±1 both preparations have the same energy 2 and differ only by a real relative phase. At all post-capture ages the individual mode occupations all along the output lane agree for the two choices.

## A single fixed positive readout

Define the sum and difference effects by

    E_±(x) = ||(Px ± U Px)/2||².

Their nonnegativity and completeness E_+(x)+E_-(x)=||Px||² were proved on the entire named carrier. Thus each is bounded by the total energy. On the whole actual output sector they are invariant under U. This is a fixed observation, not an age-dependent prescription or a reset. Its cross term uses one adjacent-step coherent comparison; it is not diagonal energy readout of the separate Haar modes. Both effects vanish initially.

For x_t after capture, ⟨Px,U Px⟩=t and E_+(x)= (1+t²+t)/2. Hence for t=+1 and t=−1 the same effect gives 3/2 and 1/2, i.e. 3/4 and 1/4 of the common energy, permanently from round two. The other effect supplies the complementary fractions. This positively answers preservation and distinguishability of the phase signal with this observation. It is not sharp discrimination, a rule selecting an individual event, proof of access by a finite primitive word, or persistence in a fixed finite-depth window. The same fixed cut contains an infinite forward lane and the underlying state moves along it. No independent escaping trigger or mobilization of ready-state energy is constructed.

## Spectral test for this same step, not a family of steps

Let z_M=Σ_(j=0)^(M−1) o_j, M>0. Native telescoping gives (U−I)z_M=o_M−o_0 and the exact energies

    ||z_M||²=M,     ||(U−I)z_M||²=2.

These finite witnesses rule out a uniform positive lower bound for U−I on the output lane. The quotient 2/M tends to zero, for one and the same U, even though its phase contrast persists. On a compatible Hilbert realization this is an approximate fixed-mode calculation; it is not a mass or a statement about all Ω dynamics. It is also separate from the oriented-history operator K of 3.0174. The earlier longitudinal covariance theorem for response-return kernels is unchanged; no boost action or extra covariance of the strong-limit implementation is claimed here.

## Validation

Eighteen new endpoints kernel-checked with Lean 4.35.0 against archive 3.0174 (see source and archive digests in the audit). Only propext and Quot.sound; no Mathlib, classical choice, or unfinished proofs. Isolated targeted build, not a full project build or canonical promotion.
