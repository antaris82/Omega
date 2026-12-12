# A fixed coherent readout of the Ω outlet tail

## Construction and verified statements

Take the actual binary–ternary Response step U, and let P be the fixed geometric outlet tail projection starting at age one. This is the entire tail, not a bounded finite-age window. On the existing named energy carrier with pairing B, use the fixed quadratic observable

    L(x) = B(Px, U²Px).

No age index is moved in this definition. On a bank of emitted amplitudes, L is exactly the sum of products of entries separated by two positions. A positive readout is

    F(x) = E(Px + U²Px)/4 = (E(Px) + L(x))/2.

The numerator identity is native; the normalized expression is between zero and E(x) by orthogonal projection and the isometry of U. This is a fixed coherent comparison of the tail with a two-step-shifted copy. It is not a diagonal intensity sum.

The global quantity G(x) = B(x,U²x) is invariant under the same U. On any pure inlet train, G is the two-slot input autocorrelation. For the actual five-pulse pair this is exactly +352 and −352, kernel-checked on the actual carrier. The fixed tail observable has an exact loss identity: if x has neither mouth excitation nor pending inlet, and has transverse coordinate t and an older output bank, then

    G(x) = L(U²x) + q t² c²,

where q is the transverse energy coefficient and c is the return factor. In two extra rounds U moves all old packets two slots and writes two fresh slots. The two newly written slots are orthogonal to the shifted bank in the lag pairing; the only omitted contribution is the displayed transverse term. Both slots and the projection here are existing Ω objects. The resulting lag defect itself is kernel-proved to scale by c² on each further unfed round.

## Exact binary–ternary consequences

Let m be the number of additional rounds after the distinguished five-pulse readout. The unfed reserve decays by r = c² = 9/16 each round. The reserves immediately after the readout are 1008 for the quiet slot and 63/4 for the bright slot. For m >= 2 the fixed tail lag values are

    quiet:  +352 − 1008 r^(m−1)
    bright: −352 − (63/4) r^(m−1).

Both total tail energies converge to 1682; their difference vanishes. The positive fixed readout instead tends to 1017 and 665. For unit-energy versions the limiting contrast is 352/1682 = 176/841 (about 20.93 percentage points). These limit and fraction calculations are analytic consequences of the recurrence and the native identity, independently checked in exact arithmetic for 126 cases. There is no infinite-operator convergence theorem in this module.

## Scope

The same fixed geometric cut and coherent operation distinguish the two preparations without following the moving marked packet. But the test accesses the entire tail and retains the source phase correlation; it does not reconstruct the singled-out packet among arbitrary sources, identify a localized stable event, or show that such readout is realizable by an apparatus with finite spatial or coherent access. The prepared source phase remains the origin of the difference. Nothing here requires or derives an event law.

Targeted Lean 4.35.0 check on CNNA 3.0177 with staged Response files, including GenesisDRPFivePulse; no production Lake build or 3.0185 integration.
