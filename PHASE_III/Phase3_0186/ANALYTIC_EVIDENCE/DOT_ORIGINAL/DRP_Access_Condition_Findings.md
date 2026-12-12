# Exact regional access cost for one Omega Response port

The preceding inversion made the fresh signed output history compatible
with arbitrary terminal transverse amplitude. This module adds an actual
regional observation that removes that ambiguity, and measures how weak
that observation becomes as it is made earlier.

Let a prescribed signed emission list have N entries. Let the two inverse
preparations have terminal transverse amplitudes u and v, and let them carry
the same following pulse. At a prefix of j steps (0 <= j < N), the old
outgoing bank is identical for the preparations. The full fixed geometric
projection consists of that bank and the current mouth component. The
distant inlet train is killed exactly by this projector, as is the
transverse mode. The mouth amplitude difference is

    -d (u-v) c^(N-j-1).

The squared Response distance of the entire projected vectors is therefore

    c^(2(N-j-1)) [d (u-v)]².

These statements use the actual global carrier, the same fixed regional
projector and the same autonomous Response step. They do not replace the
projector with a scalar population model. A single exact signed mouth tap,
combined with the specified signed output history, determines the terminal
amplitude in this scalar inverse family when both c and d are nonzero.
The mathematical inverse is not a uniform finite-resolution reconstruction.

## Relation to the next response

For terminal memories +ck and -ck and the common pulse -dk, the next fresh
amplitudes are 0 and -2cdk. The expression above is then exactly
c^(2(N-j-1)) times the squared magnitude of the nonzero future amplitude.
The binary/ternary factor is (9/16)^(N-j-1). The last preterminal mouth
observation retains the full contrast; early observations do not see a
uniformly separated signal. The subsequent complete endpoint projection
can nevertheless coincide for the pair, as proved in the inversion module.
These are differences of actual projected vectors, not event probabilities.

Exact signed mouth information eliminates the ambiguity in this modeled
one-port family. This does not prove accessibility of an exact signed tap
in a physical detector, nor finite-window observability of the complete
Omega exterior. The inverse preparations depend on the prescribed horizon.
No event law, reset, ready-state metastability or unique source selection
is assumed or established.

## Same-carrier energy comparison

The squared global distance of the inverse preparations remains constant
under the autonomous step. At the common endpoint it consists of their
transverse difference alone. The visible fraction at a prefix is exactly

    (1-c²) c^(2(N-j-1))

times that same global squared distance. At the binary/ternary port the
factor is (7/16)(9/16)^(N-j-1). A small early regional difference does not
imply a small global perturbation.

The rational recurrence was independently checked with 120,300 exact
equalities over horizons 1 to 6. This is separate from the carrier proof.

## Validation

19 theorem endpoints passed a targeted Lean 4.35.0 build and an axiom
audit. The only reported axioms are propext and Quot.sound. Baseline:
3.0177 with the detached native port and GenesisDRPTraceInversion modules.
No whole-project build or 3.0185 production integration was run.
