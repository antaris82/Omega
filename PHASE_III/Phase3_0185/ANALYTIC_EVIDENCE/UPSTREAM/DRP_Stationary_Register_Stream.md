# A periodic source joined to the protected Ω registers

This revision replaces the last delivered `GenesisDRPProtectedBridge.lean`.
It uses Phase 3.0177 with the existing DRP overlays. The mixed response
step, two lateral registers, and writer are unchanged.

## Native bridge

The mouth, transverse memory, full remaining inlet train, and emitted
binary bank are orthogonal to the senary register arms on the actual
Ω Response carrier. This matters because the transverse memory is not
a state in the original binary output alone. Consequently the paired
register advance is transparent to the full evolving source state.

The protected round writes the previous source pair into two symmetric
packets, preserves older records, and takes two autonomous source steps
to produce the next pair. The writer does not change the remaining
source train, the mouth, or the transverse memory. There is no reset,
external insertion between rounds, or new choice of operator. An
induction runs this for arbitrary finite numbers of blocks. Starting
from an empty emitted bank and empty registers incurs one block of
latency, after which each further round adds a new protected cohort.

## Scope of the source condition

The theorem uses a two-step periodic local source profile, not a
stationary normal state of the complete Ω carrier. The local memory
returns to its starting value after each block while the undispatched
inlet shortens and the output archive grows. Longer horizons use longer
finite preparations. This supplies a reproducible finite-prefix
stationary-response example, not perpetual energy from one finite state
or a construction for arbitrary stationary source density operators.

## DRP check against the primary source

Neumaier and Stör, [*Measurement in a Laplacian Quantum Universe*, §§4.3–4.5](https://www.mdpi.com/1099-4300/28/11/1265), distinguish an instrument model (MI1)
from emergence of event-rate statistics (MI2). DRP asks for a well-defined
yes/no response at each localized detector element and stationary
mean count rates that are nonnegative, additive and positively homogeneous
in the source density operator; their sum is the source intensity and
each element must respond to at least one source.

The actual Ω construction now jointly realizes finite-prefix source
drive, coherent response and orthogonal, protected storage. It still
does not derive sufficiently persistent local equilibrium, an event
defined by a steep macroscopic rise, a stochastic count process, or
count-rate linearity on the full stationary source cone. Two nonzero
stored energies in one block are not two events or one chosen event.

## Exact binary–ternary example and evidence

For the repeated inlet amplitudes (8,6), the actual memory state
goes from (0) to (-16) and back to (0) per source block, and the
two emissions are (-6,-8). The source bank lists newest first,
so its pair is ((-8,-6)=(-7-1,-7+1)). The writer records the two
amplitudes ((-7,-1)), with energies (98,2). Their sum equals
the block input energy (8^2+6^2=100). The stored cohorts are distinct
for different block positions. The local periodicity is a mathematical
preparation condition, not a physical time law.

Lean 4.35.0 checks nine new native endpoints (79 total). They include
the arbitrary finite horizon starting from the empty bank, the exact
binary–ternary stationary coefficient instance, and the per-cohort readout
energies. Only `propext` and `Quot.sound` occur in the native audits.
The small `DRPPeriodTwoArithmetic.lean` file independently checks the
same arithmetic with cleared denominators and uses no axioms; it is
not imported by the native module. No full project build was run.
