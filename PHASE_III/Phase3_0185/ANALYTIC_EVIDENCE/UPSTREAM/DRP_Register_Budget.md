# Exact energy and threshold capacity of Ω write histories

This revision replaces the preceding `GenesisDRPProtectedBridge.lean`.
It extends the actual continuous Response carrier construction on the
verified 3.0177 archive and existing DRP overlays, without changing its
writer, advances, cuts, or age-resolved projections. The local Lean 4.35.0
target check passes 13 new audited endpoints, 70 total; reported axioms
are only `propext` and `Quot.sound`. No full project build or finite primitive
synthesis is claimed.

## Exact global accounting

The composed register writer is a pairing isometry: each normalized
Householder swap is self-adjoint and involutive on the actual carrier.
The entire protected round and every finite iterate consequently preserve
the global Response energy, without assumptions on exterior preparation.

At a single final snapshot, choose any duplicate-free list of sharp
cohort labels (channel, age). Orthogonality gives a constructive finite
energy split: the sum of the energies of the chosen projected cohorts
plus the energy of the remaining vector equals the snapshot energy.
The proof subtracts one projection at a time; each subtraction leaves
the subsequent projections unaltered. In particular, if all selected
cohorts belong to the observed history, the earlier pullback theorem
gives
[
  E(x)= sum_{(b,j)in A}
    E!left(S^{m sharp}_b W^{N-1-j}xight)
    +E!left(	ext{remainder at round }Night).
]
Here (A) is any finite duplicate-free collection of channel-age labels
with (0le j<N). The complete history includes both channels at every
such age. The proof does not sum repeated snapshots of one stored
record, which could count the same energy repeatedly.

## Consequences for DRP

- A finite isolated preparation supplies at most its initial energy
  across all certified distinct writes. Extending the horizon does not
  produce a positive asymptotic mean write energy per round.
- If (m) distinct certified writes each have energy at least some chosen
  (q>0), then (mqle E(x)). This is a capacity theorem for an externally
  specified threshold; it does not select that threshold or identify an
  event with a threshold crossing.
- An explicit genuinely written cohort of amplitude (a) has exact
  energy (2a^2) at every age. The discrete set of labels does not itself
  quantize their energies or supply a minimum nonzero deposit.
- A genuinely stationary positive flux needs its own energy accounting,
  for example a supplied or limiting preparation; it is not contradicted
  by the finite closed-orbit bound. A rule producing exclusive, counted
  events and the general DRP rates remains open.
