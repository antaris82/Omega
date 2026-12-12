# Source-only calibration of the protected Ω detector

## Native result

Let the actual protected round be the existing `ffDRPProtectedRound`, including its constructive lateral transport limits. Fix the binary detector and a compatible partner cut. The complete input class constructed here lies on the named Ω Response energy completion. It is not a tensor-product replacement of that carrier.

The native port map `(a,t) ↦ (e,s)` is invertible over the actual scalar carrier:
`a = c e − d s`, `t = 2 e + c s`, with `c = 2λ−1`, `d = 2(1−λ)λ`.
Both orders of composition are checked for the actual scalar definitions using the project's finite polynomial checker and its soundness theorem.

Use that inverse to generate a four-slot source train from the prescribed emission pattern
`(c³(α+β), c³(α−β), −c(α+β), −c(α−β))`.
The native theorem verifies zero transverse memory both at the input and after those four active slots. A leading zero in the pending train makes the entire initial condition a source-only vector: the mouth, reserve, outgoing bank, and both actual fixed cuts start dark. The first fixed round simply brings the first nonzero source coefficient to the mouth. In the two basis preparations this coefficient is common, namely `c²`, even after loading it. Both inputs run under the same round; neither the schedule nor the register operators depend on the input. All coefficients are assigned to genuine lateral inlet modes before interaction.

The input map is linear on the actual carrier, with mutually orthogonal basis inputs `x(1,0)` and `x(0,1)`. From round four onward the two fixed output cuts read precisely
`(G α², G β²)`, with `G = 2(c² + c⁶)`.
The projected vectors reconstruct the entire evolved state, with no residual carrier energy, so these two values sum to the original energy. This is a completeness result on the whole calibrated two-source span, not just the two basis examples. The native result is stated for arbitrary coherent real coefficients on the intrinsic scalar carrier. If `c = 0` the particular coding degenerates. No complexification is required.

## Exact binary/ternary arithmetic

The upstream coefficient identification gives `c = −3/4`, `d = 7/32`. Independently, the supplied Fraction script verifies 81 coefficient pairs, including the basis source lists
- `[0, 9/16, 15/64, −57/64, −9/16, 0]`
- `[0, 9/16, −57/64, −15/64, 9/16, 0]`.

Here `G = 3033/2048`. For nonzero input the relative record weights are therefore exactly `α²/(α²+β²)` and `β²/(α²+β²)`. This ratio interpretation does not assign probabilities or counts. For both coefficients nonzero the same fixed reversible round writes both channels. The shared empty detector is genuinely derived from geometry of the inlet, but the upstream source pulses were calibrated, not generated from a canonical stationary source. Nothing here proves metastable energy amplification, single-event selection, or the full DRP.

## Verification boundary

Detached Lean 4.35.0 build on CNNA 3.0177 with staged detector modules. No reduction to a local star, no production 3.0185 integration, and no whole-project build. The new proof does not claim that a single finite word of bare reflections implements the protected round.
