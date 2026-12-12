# Matched loading of the actual mixed-arity Ω port

The existing port is used unchanged, on the same global Response energy carrier. Write c for its self-amplitude, q for the energy of the raw transverse mode, and d=2q for its transfer coefficient. The port sends a mouth amplitude a and a raw transverse amplitude t to new memory -2a+ct and output ca+dt. The established energy identity is c²+2d=1.

## Finite loading from the inlet

Take N pulses a_j=-d b c^(N-1-j) for j=0,...,N-1. The input state is a packet in the actual orthogonal geometric inlet; there is no initial mouth or memory amplitude and no preloaded output. The first step merely moves the leading pulse to the mouth. The same step is used throughout. No reset or operator switch is made.

Compare with a trajectory starting its N active rounds with memory b c^N. That comparison emits zero, and its memory after j active rounds is b c^(N-j). Starting instead with zero memory has signed error (actual minus comparison) e_0=-b c^N. The error advances by multiplication with c and emits d times that error at each step. The actual final memory is therefore b(1-c^(2N)). The output coefficients, in forward emission order, are -d b c^(N+j).

The orthogonal inlet-packet energy I_N is q b²(1-c^(2N)). The final transverse mode has energy (1-c^(2N)) I_N; the orthogonal emitted bank has energy c^(2N) I_N. The bank-energy identity is computed on the actual Response vectors, not on a substitute matrix model. For the binary/ternary port c=-3/4, so the emitted fraction is (9/16)^N, about 1.0023% for eight active rounds. The signs b and -b give opposite stored phases at the same energy by changing the source train, not by changing the detector or its step.

## Separate analytic comparison: optimality

For an arbitrary N-pulse sequence with zero initial memory,
t_N=-2 Σ_j c^(N-1-j) a_j. Finite Cauchy–Schwarz and 4q=1-c² give
q t_N² ≤ (1-c^(2N)) Σ_j a_j². Equality for a coupled port is obtained by the proportional pulse train above. Thus, for fixed target stored energy E, the minimum emitted energy in this inlet model is E c^(2N)/(1-c^(2N)), for N>0 and |c|<1. The arbitrary-input inequality and its equality cases are analytic here, not claimed as new Lean theorems.

## Scope of the result

This is coherent loading with controllably small emission, not a spontaneous choice of sign or an autonomous ready state. A nonzero unforced memory still emits on the immediately following step when d≠0; the same port that loads it is open. The finite trains consume the stored energy rather than trigger the release of an already isolated supply. Taking N to infinity does not by itself construct an exact trajectory from a common finite reference step: the largest pulse moves deeper into the inlet as N grows. A common endpoint alignment and an actual native completion would be required for a two-sided limiting preparation. A separate structural problem is to find an Ω-stable reserve that the actual source interaction can open.

Targeted Lean 4.35.0 check against the available 3.0177 source baseline with the detached DRP dependency modules. No production integration or full project build is claimed.
