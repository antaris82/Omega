# A Genesis orientation from two retained-center DtN stages

Baseline: CNNA 3.0172. The new module is a detached Lean 4.35.0 check, not a production integration or canonical full build.

## Reused structures

- `LocalStar.HistoryDuality`: the mandatory marked histories use the symmetric center-retaining matrices `respR (single i)` and `respR (pairSel i j)`. The historical skew is the commutator of the later with the earlier matrix, on their common labelled star coordinate carrier. The opposite history retains child j first; it is not merely a different spelling of the same matrix product.
- `G136OmegaMarkedRBridge` and `G142OmegaHistoricalSkewChart`: the marked star is read from actual Ω potentials, and the historical alternating form is already defined there. `G154HistoryHaarProgress` supplies actual response witnesses for its sign.
- `G204HistoryDtNOrderObstruction`, `G401ResponsePredecessorObstruction`, `G412ResponseTerminalRecovery`: executed final free DtN forgets insertion order while the distinct predecessor responses retain which terminals were present.
- `G592HaarEdgeCoordinatePair`: unit edge vectors on the named Ω energy completion read actual edge drops. R252 supplies base-pin invariance of the pairing.

## New checks

1. Even the executable boundary-current calculation on a marked star with center retained is the sum of products of the selected oriented edge drops. A pinned sibling extension attains the variational lower bound. Bilinear polarization identifies the exact current for arbitrary two boundary functions. For the one-child and two-child stages it agrees, as a bilinear form, with the two marked `respR` matrices.
2. The historical marked commutator is exactly the two-edge alternating form. Its representing operator on the full named response carrier is `ffGenesisDtNJ`, the difference of the two opposite outer maps on the unit edges. The earlier label maps to the later one and the later to minus the earlier. The reversed history gives the opposite sign. Its square is minus the two-edge projection, not minus the global identity.
3. Changing the energy base pin intertwines the operator with no sign change. This is not a transition between different ordered edge-pair charts. In fact, for three strictly ordered child labels, the two overlapping pair operators give different values on their common edge, so they cannot both be restrictions of one operator even if linearity is dropped.
4. The two matrices after a separate center Schur elimination are both symmetric and unequal but commute. Thus the relevant claim about inequality is on the retained-center, nonempty, nested R path; inequality cannot replace the marked comparison in general. Compressing or separately representing both inputs before taking a commutator is not the construction certified here.

The signs are fixed relative to the constructive order of the marked history. No physical chronology follows. A global J would require a compatible family of active planes and a constructive completion. A disjoint matching of consecutive child labels is a candidate in the existing ordered presentation, not yet derived as uniquely appropriate or formalized as a global operator.
