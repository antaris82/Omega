# Finite-horizon imitation and cross-round coherence of Ω Response records

This revision replaces the previously delivered `GenesisDRPProtectedBridge.lean`.
It preserves all 27 previous audited endpoints and adds 17 more. All were
checked with Lean 4.35.0 on the actual named Carrier of Phase 3.0177 and its
existing DRP overlays. The axiom report lists only `propext` and `Quot.sound`.
No full project build, finite primitive-word synthesis, or physical measurement
implementation is claimed. Nat is used only to index finite bursts and rounds;
modes and supports remain on the existing Ω Response carrier.

## Exact finite-horizon imitation

In either register, with inlet modes (Y_j) and output modes (X_j), prepare
a burst of (N) disjoint symmetric pairs (Y_{2j+1}+Y_{2j}). Its Response
energy is exactly (2N). It is initially dark in both output registers, the
original binary input and output cuts, and the original foreign cut. This is
a single global preparation; no input is supplied or reset between rounds.

Under the same protected round (W=V^2G), the front pair arrives as
(X_0+X_1). On the next round the writer swaps that packet back into the
original Response output arm while a fresh pair arrives. The old packet is
transported past the writer's source window and cannot re-enter the two
registers. This gives a closed finite-burst normal form on the actual carrier.

For rounds (1,ldots,N), both register energies and the previously used
within-state lag (langle Px,V,Pxangle) of the occupied register are
identical to a genuine protected record: the occupied cut has energy 2,
the other has energy 0, and the lag is +1. Once the burst runs out, both cuts
are identically dark from round (N+1) onwards. The linear energy cost is
exact for this construction, not a universal lower bound for all ways of
imitating these observations.

## A sharper native test

For consecutive global states (x,y=Wx) and fixed occupied cut (P), use
the cross-round pairing (langle V^2Px,Pyangle). It compares the next
regional state to the actual advance of the previous regional state. While
both sampled rounds are inside the burst, the result is 0 for the burst
and 2 for the genuine record. The genuine record follows the advanced
packet (V^2Px). The burst is replaced by a fresh packet in an orthogonal
slot instead. The theorem does not require resolving the age of a packet.

This separates replacement from persistence for the two explicit families.
It does not prove a universal preparation criterion or identify the same
entry under arbitrary coherent drive. Using this pairing as an operational
measurement would additionally require a coherent comparison setup or
synthesis of the corresponding observable. No event law, stochastic
injection, or physical clock is assumed.
