# The hidden coordinate in the signed regional response

## Native regional projection

For the specific adjacent spectral planes of 3.0199R, the actual base cut
projects the chart state (x,y) to (x,0). This intertwines the existing
adjacent-chart transport exactly. These are native theorems about the
response projections on these chart images, not assumptions about all
regional readouts.

## Two exact readings and the continuum rate

Let lambda be the adjacent eigenvalue and tau the chord tick of the
actual doubled step. The signed reading of the base cut at zero and after
that step is exactly

    x_0 = x,
    x_1 = (1-tau²/2)x + (1-2 lambda) tau y.

Lean proves that the pair of exact signed readings determines both
coordinates at every adjacent arity. The regional output at just one
instant does not. After division by the chord tick, the finite difference
is -(tau/2) x + (1-2 lambda)y and tends to y at fixed (x,y). This is
consistent with the -J flow, whose first-coordinate derivative is y.

## Precision and meaning

If the observed x_0 and x_1 have absolute errors at most eps_0 and eps_1,
the error in this finite-difference estimate relative to y is bounded by

    (tau/2)|x| + 2 lambda |y| + (eps_0+eps_1)/tau.

The noise scaling is not an artifact of that estimate. For (x,+y) and
(x,-y) the first readings agree exactly, and the second readings differ
by twice (1-2 lambda) tau |y|. The proof constructs a common admissible
reported value at the midpoint whenever each second-reading uncertainty
is at least (1-2 lambda) tau |y|. The limit therefore preserves recovering
capability only under suitable signed measurement precision, not by
improving a fixed absolute error automatically.

The injectivity uses the signed coefficient, not unsigned energy.
The executable dynamical model is unchanged, and the theorem says
nothing about postselecting a record or counting a physical event.

## Verification

Thirteen isolated Lean 4.35.0 endpoints against SHA-verified 3.0199R
(df0d7a6fd2adfb78040442b50045a481838d67cd1c2860673bba5939aa6d9cfe).
The three native projection results have no Mathlib or classical choice.
The ten classical comparison statements use the existing optional real
evaluation and the separately verified FoilChordClock module.
No full build or production merge.
