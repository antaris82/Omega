# Future research candidate: P55 — a nontrivial global angle eigenmode

**Status:** Open for the intended spectral application; not a proof of impossibility. This record is **staged** and has not yet been added to the existing `FUTURE_RESEARCH/INDEX.tsv` or central registry.

## Exact defined condition

`OmegaHaarAngleMode p a d l U` is defined in:

`Interfaces/LocalGlobalBridge/Rootless_Global/G570HaarAngleEigenplane.lean` (definition beginning at line 11).

It is a pair of conditions on `U : OmegaHaarNamedEnergyCompletion p`:

1. Re-minimizing at index `a` fixes U.
2. The angle operator for indices `a,d` acts on U as scalar multiplication by l.

The spectral-complex construction may additionally require a scalar `r` with

`(r*r) * ((1-l)*l) = 1`.

A proof of `OmegaHaarAngleMode` for **some U** should not automatically be interpreted as a nontrivial spectral bridge. The zero vector can satisfy homogeneous eigenvalue relations; the intended spectral application must state any **nonzero**, normalization, marked-index, or eigenvalue restrictions explicitly.

## Already present conditional reduction

`omegaHaarAngleMode_of_selectedTrace` in `G575HaarBinarySpectralTarget.lean` derives the mode from (a) fixedness, (b) a balanced stage whose trace matches the re-minimized response and (c) an explicit equality making the stage image a scalar multiple of U. Those data are **hypotheses**, not a general existence proof.

`omegaHaarLocalPlaneMap_intertwines` in `G574HaarLocalAlgebraObstruction.lean` assumes both a mode witness and the real normalizer identity. This theorem is a valid conditional result; it does not provide the assumed witness.

## Actual proof obligation

Construct explicit `p, a, d, l, r, U` satisfying the relevant hypotheses of the intended intertwining theorem with every required nondegeneracy condition, **or** prove a scope-restricted obstruction, or demonstrate that the desired consequence does not require those spectral hypotheses.

The exact quantifiers must be fixed **before** formalization. “A mode exists” is too weak if it admits the zero vector or a degenerate choice that cannot support the intended complex plane.

## Valid progress / restart triggers

- Construct a concrete nonzero balanced stage with the necessary eigenmode and normalizer, with a Lean kernel proof.
- Exhibit a counterexample to the required mode on a precisely specified carrier/index class.
- Derive the relevant geometric bridge from a weaker premise, proving redundancy of the strong AngleMode contract.
- Obtain a new project-internal spectral classification that forces the required mode.

A new conditional theorem that merely assumes `OmegaHaarAngleMode` does **not** close P55.

## Literature status

No external literature comparison or nonexistence proof is claimed here. The Tübingen logic script is a reference for the general discipline of stating and discharging assumptions, not a source of spectral eigenmodes.
