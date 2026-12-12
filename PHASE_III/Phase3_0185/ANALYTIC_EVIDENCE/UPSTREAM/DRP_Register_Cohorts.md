# Exact provenance of age-resolved Ω register packets

This revision replaces the last delivered `GenesisDRPProtectedBridge.lean`.
The original Ω carrier, binary source bank, mixed step, writer, and two
senary register sectors are unchanged. The new results check against
Phase 3.0177 and the existing DRP overlays in Lean 4.35.0: 13 new audited
endpoints, 57 total. The only reported axioms are `propext` and `Quot.sound`.
This is a targeted native check, not a full build or production integration.

## An exact test for arbitrary global states

Write (W=V^2G) for the existing round (writer (G), then two advances),
(S_b) for the original coherent source packet in channel (b), and
(R_{j,b}=X_{j,b}+X_{j+1,b}) for the symmetric register packet of age (j).
The proven signed coordinate identity is
[
  langle R_{2+2n,b}, W^{k+1+n}xangle =
  langle S_b,W^kxangle .
]
It holds for every global starting vector (x) on the existing carrier,
both channels, and arbitrary nonnegative (k,n). No assumed darkness,
source stationarity, or exterior preparation appears in this equality.
It follows by pulling the register packet back through two isometric
advances and the actual writer. The fresh packet pulls back to the source
packet; older packets pull back to their own previous register positions.

The normalized rank-one readouts of these age-labelled packets belong to
their respective fixed regional cuts, are self-adjoint idempotents, and
annihilate one another for different channels or ages. Their energies
agree exactly with the corresponding sharp source energies. In
particular, no signal in the original binary output in a given round
means no symmetric register contribution from the corresponding write
cohort at any later age. Conversely a nonzero certified coordinate
implies a nonzero source coordinate in the identified prior round.
This is a provenance test of the write operation on the given carrier,
not a claim about how the source coordinate itself was prepared.

## What happens to the imitation?

Every positive-age written-cohort projector is zero on the previously
constructed symmetric bypass burst while it is active, even though its
fixed-cut energy and its within-state lag equal those of a written
record. At a single snapshot the burst fills the register front
(R_{0,b}), which is outside the family of certified written cohorts.
A later genuine cohort is distinguished by an actual sharp regional
effect, not by comparing states across rounds or assuming an event.

## Limits

This sharp readout resolves the symmetric packet within the sector; it is
not the original whole-cut energy readout. Its relation to the available
primitive reflection words has not been synthesized. We do not infer
a source probability law, exclusive clicks, or DRP count rates from
these sharp energy identities. The next constraint is to bound
age-resolved extraction capacity and identify an autonomous mechanism
that turns these certified cohorts into counts without assuming that
each nonzero amplitude constitutes one event.
