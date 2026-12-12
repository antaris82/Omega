# A uniform trigger bound and a local relaxation test on Ω Response

The new module `GenesisDRPMetastability.lean` imports the preceding
`GenesisDRPProtectedBridge.lean` (the revision with the exact local update
and finite-history obstruction). It does not modify that module or the
response law. The native target uses Phase 3.0177 with the established DRP
overlays.

## Testing release rather than persistence

Let (r) be the actual prepared global state and (u) an additive
incoming state, compared with the same preparation without (u). Let
(T) be a common additive, energy-nonincreasing evolution and (P) a
fixed actual cut. In the formalized detector, (T=W^n) for any number of
rounds, and global Response energy is conserved. The exact vector contrast
is (PT(r+u)-PT(r)=PTu).

If the preparation is dark in the output at the comparison round, the
triggered output has exactly the energy of the output from (u) alone,
which is at most (E(u)). This holds independently of the size of the
stored preparation. A dark response does not imply an absent reservoir;
the bound is an independent restriction of the present additive encoding.

If there is background energy in the output, define the difference
(Delta=E(PT(r+u))-E(PTr)). The native squared bound is
[
  Delta^2 le E(u),[2E(PT(r+u))+2E(PTr)].
]
If both compared global energies are at most (M), any positive excess
of at least (q) therefore needs (4M,E(u)ge q^2), uniformly over all
rounds and all fixed cuts. No threshold was imposed: (q) is a test
target, not a detector parameter. The result excludes a fixed release
contrast from arbitrarily small *total* input energy at bounded
preparation energy, even after arbitrarily many rounds of this law.
It does not exclude long weak drive: the energy of an actual finite
orthogonal inlet train is the sum of its squared amplitudes, and the same
bound uses that total. Nor does it conflate locally weak readout with
a small difference between global joint preparations.

## The available local equilibrium test

Under identical drive, transverse memory differences of the actual
binary–ternary port are multiplied by (9/16) per protected two-step
block. The iterated difference law is exact and the scalar memory has at
most one period-two fixed point for the same drive. The previously
constructed periodic source provides a witness of existence for one
drive. This is a result about synchronization of that local memory
variable, not about a thermodynamic equilibrium or about all degrees
of freedom in the detector. It excludes bistability in this scalar
memory, not in every possible CNNA device.

## What a constructive continuation must change

A promising test is to encode two joint source–detector preparations
with the same regional ready state and small, equal local incoming
energy but distinct global correlations, then evolve both by one
intrinsic law. Check reservoir depletion and stable final changes
relative to their respective untriggered baselines on the same carrier.
A sustained input or a growing sequence of detector preparations are
mathematically different alternatives. None is presumed to yield
a barrier, metastability, a countable event, or the DRP.

## Verification

Sixteen new public endpoints passed the targeted Lean 4.35.0 check.
Only `propext` and `Quot.sound` occur in the audit. There was no
full project build and no new postulate for a barrier or event.
