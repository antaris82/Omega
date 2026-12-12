# A fixed detector cannot amplify away the input overlap

Baseline: CNNA 3.0167, archive SHA-256 `ee180158f8a46f2f22a469a1c5e1fcf1d410b69ffa563ccd334f6be9e6228e4b`. This is a constraint on interpreting the previous phase read as detector amplification. It applies to a single input, with the same apparatus preparation and same subsequent operation for both alternatives. It is not a stochastic law or a detector construction.

## The actual two phase preparations

At the binary spine sector P_2(u), let x be the existing binary unit evaluation and v=(I-P_2(u))y the exterior of the ternary contrast eta_(3,u,0)-eta_(3,u,1). The full-tail comparison of 3.0167 gives ||v||²=3/4, and x is orthogonal to v. Then

    psi_+ = x/2 + v,   psi_- = x/2 - v.

Both are unit vectors, the same vector x/2 is initially visible, and the initial sector weights agree. They are **not orthogonal**: <psi_+,psi_->=-1/2. Lean proves the overlap formula on the named carrier; the particular norm 3/4 belongs to the analytical gradient realization. The shifted or polynomial phase read distinguishes their values by a strictly positive amount, which is a sensitivity result, not asymptotically reliable discrimination.

## Native bound, all primitive word lengths

For any finite word W of the existing primitive reflections, any actual final sector projector R, and the very same W in both cases,

    Delta = ||R W psi_+||² - ||R W psi_-||²
          = <W x, (2R-I) W v>.

The finite word is an energy isometry; (2R-I) is the existing energy-isometric native sector reflection. Nonnegativity of the squared norm after removing the unit x-component gives the squared pairing bound directly (no square-root operation in the native statement). Therefore

    Delta² <= ||v||² = 3/4.

The native theorem allows any word length, any final sector, and general energy-isometric linear pre-processing on the named carrier. A theorem specializes the input to the actual binary R249 unit and any actual exterior component. It does not impose initial support on a primitive tree in place of Response.

## Consequence for general positive readout and redundant records

On the compatible Hilbert realization, for any effect 0<=E<=I on the full output carrier, T=2E-I is a self-adjoint contraction. With the same common preparation/isometric encoding, the previous argument applies with this contraction instead of an actual reflection. The result is also valid for complex-linear readouts on a compatible complex description, using the real part of the mixed pairing; the two alternatives here differ by a real sign and the native proof introduces no complex structure.

A common enlargement of the apparatus by a fixed ready state, further coherent unitary evolution, or any finite outcome register with a readout declaring one of two labels still defines one effect on the input through pullback. This is why the bound does not depend on the number of records. A no-click result must be counted or assigned a label when evaluating unconditional success; post-selection on successful runs evades the unconditioned comparison only by changing the question.

If the effect is calibrated as a binary classifier, let e_+=1-<psi_+,E psi_+> and e_-=<psi_-,E psi_->. Then (e_++e_-)/2=(1-Delta)/2, so the mean error and therefore the worst error are at least

    (2-sqrt(3))/4 = 0.066987... .

In particular no sequence of larger record banks can make both errors <=1/16 on this one input. The Hilbert effect bound is sharp with an unconstrained readout: the projection onto the normalized sum of x and v/||v|| saturates it and gives equal class errors. That projector is not asserted to be a primitively available Ω operation. Symmetric perfect registration needs a different encoding, for example orthogonal alternatives, or an explicitly weaker success criterion. Repeated independent new inputs would be a different resource, not extra memory for this single preparation.

This leaves room for Balian/Sewell-style amplification of a **classical record** after a discriminating interaction; it cannot turn these two nonorthogonal single preparations into two perfectly distinguishable records with probability approaching one. The result supplies no physical event or collapse rule. The Lean validation is isolated, not a full-project build.
