# Positive detector effects on the named Ω Response carrier

These modules extend the native fixed 180-reflection, two-transport
detector proof. They do not define a stochastic outcome, an instrument
state update, or a physical clock. The effects describe which portions of
the original energy are registered by a specified finite readout after
the joint original-cut dark projection D.

## First registration

For each side b let v_b be the actual dark row constructed from the
shared response word. Its effect sends x to B(v_b,x) v_b. The two
effects are symmetric and positive, annihilate each other, and each
satisfies F_b^2=(5/9)F_b. In particular these are scaled projections,
not sharp orthogonal outcome projectors of weight one. On states dark
at the original cuts, their energy coefficients are exactly those read
in the first newly stored pair under the actual detector step.

The unregistered contribution F_0=I-F_L-F_R is symmetric and positive.
The completeness identity is shown as equality on every carrier state.
Its sharp quadratic floor is

    B(x,F_0 x) >= (4/9) B(x,x).

The unregistered operator multiplies either nonzero dark row by 4/9,
which attains the floor. The 4/9 describes energy not included in the
specified readout. It is not a detection probability or global
dissipation.

## Arbitrary finite readout

Each slot combines a label and a positive delay. Pairing with its
joint-dark backward row is exactly the signed mouth readout after
applying D to the initial state and advancing the existing autonomous
operator. The squared coefficient is the value of its associated
symmetric positive rank-at-most-one effect. For any duplicate-free
finite slot list the sum cannot exceed the input energy; the
orthonormal backward precursors give the bound, and D is contractive.
Define the residual as identity minus the actual effect sum. The
complete family is positive, symmetric, and sums to identity on the
same carrier. Adding a new slot splits its effect off the old residual
by an exact operator equation. There is no need to change the dynamics
or re-prepare the state between those comparisons. For every duplicate-free
finite aperture the residual energy is exactly the sum of two terms: energy
in the original full cuts and energy of the jointly dark state orthogonal
to the selected backward precursors. No physical loss is inferred.

This is the algebraic content of a finite positive-operator-valued
readout on the real energy carrier. It does not import a probability
rule or assert a realized outcome. It is independent of the still
unfinished connection between the sixteen exact escape probe
fractions and the native Response-word certificate. In particular no
uniform positive lower bound for the remainder at arbitrary horizons
is asserted here.

## Reproduction

The detached modules use Lean 4.35.0, with no Mathlib or classical
choice in audited endpoints. Reproduce with:

    bash VERIFY_EFFECTS.sh /path/to/compiled/CNNA/.lake/build/lib/lean \
      /path/to/CNNA_Autonomous_Detector_180_Lean_Review.zip \
      /path/to/CNNA_Original_Cut_Visibility_Lean_Addendum.zip \
      /path/to/CNNA_Finite_Record_History_Lean_Addendum.zip \
      /path/to/CNNA_Joint_Dark_History_Lean_Addendum.zip

The prior project delivery 3.0158 includes an analytic first-effect
discussion. This is native evidence of that construction and its finite
extension, not a production integration build of 3.0158.
