# A response-calibrated tick for the adjacent-arity continuum flow

## Two clocks, tested for the same cut pair

For the specific adjacent spectral cuts used in the existing continuum limit,
the cut roots are a parent and its child. The native G249 Green two-pole
resistance is exactly one, independent of the arity, marked child and Green
anchor. This does not invalidate G249. It shows that the unrescaled two-pole
clock cannot supply the vanishing tick of this particular rotating-plane limit.

An alternative tick uses the squared native Response distance traveled by the
actual doubled step U_p² on a unit vector of its rotating plane. On the existing
classical comparison side, let tau_p be the positive square root of that
distance. The proof gives, for every allowed chart and native input represented
by z, a squared response distance equal to tau_p² |z|². Thus the unit-vector
tick does not depend on which direction within the plane is used to measure it
or on which target comparison chart is used. It is the chord length, not an
angle convention imposed on the input. Its exact value is

    tau_p = 4 sqrt(lambda_p (1-lambda_p)),  lambda_p = (p-1)/p³.

Lean proves p*tau_p → 4, so the former 4/p scale is the first-order form of
this response measurement. The choice to count one doubled step as one such
chord remains a definition of a clock; uniqueness or physical time is not proven.

## Limit and finite certificate

For t ≥ 0 take m = floor(t/tau_p) doubled steps. The kernel proof on the
existing fixed transported Omega plane gives the same limit exp(-tJ) in
squared response energy distance. The chord does not choose the orientation;
that sign still comes from the order of the Response word in the chosen frame.

Write alpha_p = arcsin(sqrt(lambda_p)). For 0 ≤ t ≤ T the time-to-angle error is
bounded by

    |4 m alpha_p - t| ≤ tau_p + T |4 alpha_p/tau_p - 1|.

Each factor on the right is explicit and the bound vanishes for fixed T. This
is a uniform bound for the angle on bounded intervals, not a proof of global
operator convergence on all of Omega.

## Verification

Lean 4.35.0, isolated against the SHA-256 verified 3.0199R clean checkpoint
df0d7a6fd2adfb78040442b50045a481838d67cd1c2860673bba5939aa6d9cfe.
FoilGreenClockBoundary imports only native CNNA modules; its two endpoints
have no classical choice. FoilChordClock is on the existing Mathlib 4.35.0
comparison side, and its nine audited endpoints use only standard Lean real-number
axioms. No full build or production merge.
