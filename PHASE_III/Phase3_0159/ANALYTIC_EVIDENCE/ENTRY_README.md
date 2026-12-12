# Does an initially dark detector force a single registered entry?

This addendum works on the named Ω Response carrier for the actual
fixed detector step, using the existing finite first-slot synthesis,
full original cuts, invariant forward record bank and positive effects.
The term "entry" below means a nonzero response amplitude in a named
record channel. It does not mean a realized stochastic event.

## Exact normalized counterexample

Prescribe signed initial mouth amplitudes (2/3, 1/3). The existing
first-slot Gram inverse constructs the response state, rather than a
choice operator selecting an element of an abstract realization. Both
original cuts and all initial forward bank labels are dark. Its energy
is (9/5)((2/3)^2+(1/3)^2)=1, and its two first record weights are
(4/9,1/9). Their total is 5/9, the maximal possible fraction. The
unregistered fraction is the lower-bound equality case 4/9. Under
every subsequent repeat of the same operator, each initial mark keeps
its nonzero weight at its own later slot. No statement about all other
later slots is required here.

Thus full initial darkness, normalization, maximal first transfer and
actual persistent storage together still do not force exclusive
registration on the named slots.

## Additivity and a symmetric readout tie

An additive admissible class with a left-only and a right-only
preparation contains their sum. The two nonzero amplitudes coexist
in that sum without a cancellation, so such a class cannot enforce
exclusive readout for all its states. This does not assume that the
unit-energy sphere is additive. The normalized counterexample is
independent of this general additivity test.

The actual detector also permits strictly positive equal first
weights in a maximally efficient doubly dark preparation. No deterministic left/right
selector depending only on the two weights can act covariantly under
an exchange of its two inputs on every such preparation: at an
equal pair it would have to return the complement of its own answer.
This is a conditional statement about the proposed selector, not
a claim that the full detector word itself is left-right invariant.
A tie-breaker, an additional admissibility restriction, or a mechanism
beyond these data would be additional work to justify. No stochastic
law is introduced here.

The proofs use Lean 4.35.0, replayed against the detached, actual 180
construction and the compiled existing CNNA carrier. The attached
audit checks the endpoints. This is not a full integration build
for any later canonical project release. The reproducible verifier
takes the compiled carrier and six pinned ZIPs in the order shown
by its usage message.
