# Exact signed trace inversion on the Omega Response carrier

Let t be the transverse memory, a the incident amplitude, b the fresh emitted
amplitude and u the next memory. The actual mixed-arity step satisfies

    b = ca + dt,
    u = -2a + ct,
    c² + 2d = 1.

The missing inverse coordinate is now supplied together with the existing
memory inverse:

    a = cb - du,
    t = cu + 2b.

Iterating this inverse from the end of a finite chronological output list
constructs the incident train and initial transverse memory. This uses the
actual inlet, outgoing bank and fixed Response step. It is not a switchable
detector or a postulated update law.

## What the trace fixes

For any prescribed finite signed emission history and any terminal transverse
amplitude u, the modeled memory/incident-train coordinates admit exactly one
preimage. The terminal state on the actual carrier contains the prescribed
outgoing bank and the chosen transverse component. That component is dark
to the fixed regional projector.

Choosing u = 0 realizes the history at the energy of the observed outgoing
bank alone. This is a global minimum for that final regional vector at the
specified horizon: any actual Omega state with that projected endpoint has
at least that energy, by preservation of energy and the orthogonal projection
identity. The global minimum is not a claim that the finite scalar port
exhausts all preimages.

If one reconstructs the initial memory by setting the unknown terminal memory
to zero, the exact squared error in Response energy is

    c^(2N) * (initial total energy - observed bank energy).

For the binary/ternary port the factor is (9/16)^N. If the entire fresh
signed trace is zero, the initial transverse energy itself equals this factor
times the total preparation energy in this finite port family. Thus a long
silent compensating input with a fixed nonzero initial reserve requires a
growing energy budget. This does not classify the full dark subspace of
Omega outside the modeled inlet and transverse mode.

## What the trace does not fix

Opposite terminal amplitudes can be reached with the same signed output
history and equal total initial energy. One common trailing inlet pulse,
part of both initial trains, arrives at the end of the observation window.
The complete endpoint vector in the fixed regional projection is then the
same in both cases. Nevertheless the next autonomous step can make one fresh
output exactly zero and the other nonzero. For example, take terminal
amplitudes +ck and -ck and the common pulse -dk. The next fresh amplitudes
are 0 and -2cdk.

The signed emission history here does not include monitoring the incident
amplitudes or the complete regional vector at every intermediate round.
There is no claim of an ambiguity for such an enlarged observation family.
The witnesses depend on the horizon, not on a single unit-energy initial
state that defeats every horizon. The nonzero next output is an amplitude,
not an event, a threshold or a persistent detector record. The exhibited
train is allowed to be phase-correlated at preparation; it does not derive
an unforced metastable reserve or a stationary source law.

## Validation

The new module passed a targeted Lean 4.35.0 build and an audit of 23
theorem endpoints. The only reported axioms are propext and Quot.sound.
Baseline: the verified 3.0177 archive with the previously checked detached
native Response and reserve-trace modules. No production integration or
whole-project build was run. A separate exact rational countercheck verified
9,837 equalities over horizons 0 to 6 for the binary/ternary coefficients.
