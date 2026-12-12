# A fixed finite readout cannot permanently see the stored phase

## Carrier and readout class

Retain the actual named Ω response carrier and the lateral bilateral limit U of CNNA 3.0174. The phase record, proved in GenesisPersistentPhaseReadout, has a fixed positive readout F_+(x)=||(Px+UPx)/2||² with permanent 3/4 versus 1/4 fractions. This review tests the binary lateral outlet at a side anchor. It does not truncate global Ω to a binary state carrier.

The competing algebraic class is the existing ffRayFiniteSum: finite sums of longitudinal transports composed with finite expressions in the actual sector projections (allowing all available sector arities). This includes finite reflection words and their sums, with the longitudinal transports normalized as in GenesisLateralNormObstruction. This is a fixed readout class with no change of expression during the run.

## Native results

1. Any nonzero longitudinal displacement of an outlet mode is orthogonal to every outlet mode at its old side anchor. This generalizes the previous neighboring-pair formula.
2. Every finite readout in the above class has a finite address-depth bound. In the matrix of the actual outlet modes, its compression beyond that bound is a single scalar times identity, not merely an operator with a vanished neighboring entry.
3. At every sufficiently late round, the same finite readout gives the same quadratic score for both stored phase states. In contrast F_+ gives distinct scores there. No fixed finite readout in the class implements F_+ on both phase histories.
4. For every finite horizon m there is an actual finite generated positive readout that agrees exactly with F_+ on these phase packets at all ages n <= m. Use the actual buffer window W_(m+2) and the response expression T=(I+W_(m+2))P/2. The finite effect is T* T, not an asserted product of primitive reflections. This does not count primitives or prove that this algebraic readout is physically implementable.

## Norm vs strong access (analytic corollaries)

The sharp uniform operator-norm distance of the ideal phase effect from the norm closure of this finite readout class is 1/2, in the compatible real Hilbert realization. Indeed, take M consecutive outlet modes beyond the finite bound and use equal weights or alternating signs. Both packets have energy M and the finite readout has the same normalized score on both. The ideal normalized scores are 1-1/(2M) and 1/(2M), from the signed nearest-neighbor pairing ±(M-1). The uniform error is at least (M-1)/(2M) for every M, hence at least 1/2. The estimate persists to norm limits. It is attained by P/2: positivity and completeness of the two ideal effects give 0 <= F_+ <= P, so ||F_+ - P/2|| <= 1/2. This operator-norm conclusion is analytical, not a native norm theorem.

The fixed ideal effect is nevertheless accessible as a strong limit in that realization. The underlying W_l and W_l* converge strongly to U and U* by the forward and reverse named buffer results, and the window family is uniformly bounded. Thus T_l* T_l converges strongly to the ideal effect. The finite-horizon exact-readout result above is native and does not rely on this Hilbert comparison.

Conclusion: the phase information is not destroyed. The limitation concerns uniformly bounded observation resources in this specific class, with the observation geometry kept fixed. Varying the readout with the position of the moving packet or admitting the strong limit crosses that boundary. No single-event rule, no detector amplification, and no native classification of all physically available operations follow.

## Validation

Eight new Lean 4.35.0 theorem endpoints; only propext and Quot.sound. Targeted review against CNNA 3.0174 and the previously delivered GenesisPersistentPhaseReadout module (rebuilt). Digests in audit. No canonical promotion or full project build.
