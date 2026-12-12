# Autonomous generation of the phase-dependent reserve preparation

The detector port starts empty: its mouth amplitude and transverse
memory are both zero. Its entire initial state is a three-slot train in
the actual inlet, not a prepared (r+z) or (r-z) in the detector.
The same named mixed response step is applied throughout. There is no
reset, new gate, tensor factor, external change of operation, or event
rule.

## Loading the memory and exposing the joint phase

Write (c) for the self-amplitude and (d) for the emission coefficient
of the transverse coordinate. The proof derives (c^2+2d=1) from the
actual port energy pairing. For a signed drive parameter (k), take
first inlet amplitude (ck), then (2dk), and then a common mouth
amplitude (a). The first two inputs load the transverse memory to
(-2k) and cancel the newest emission exactly; the previous emitted
mode, of amplitude (c^2k), has moved to age two. The common third
amplitude now occupies the mouth. The fixed aperture reading ages
zero and one is identical for (k) and (-k). The earlier radiation
remains on the global carrier and is individually accessible through
the age-two tail cut.

For the binary–ternary step, (c=-3/4), (d=7/32).
Taking (k=-12), then (k=+12), with (a=7), gives inlet trains
((9,-21/4,7)) and ((-9,21/4,7)). Their opposite transverse
amplitudes after three rounds are (+24) and (-24); the initial
transverse reservoir was empty in both runs. At the comparison cut
both states have the same visible aperture and the same reserve
energy, 63. With the next application of the same step, one
reserve increases by 49 and the other strictly depletes. The exact
loss, evaluated in the previous reserve ledger, is (245/4).
The old radiation advances and does not change the complementary
reserve balance.

## Limits that matter for event selection

This is dynamical generation of a joint phase, not its insertion as
an initial detector state. The signed phase is still supplied by the
coherent input train; the cancellation waveform is a constructed
preparation, not an intrinsic selection criterion. The memory
allows the signed phase to leave a recent local aperture, not to
disappear from the complete history. For a fixed starting memory
and nonzero (c) the entire finite signed emission sequence
uniquely determines the inlet sequence, by a causal triangular
recursion. A finite input cannot load an initially empty port while
keeping the entire signed emission history dark. No metastable ready
state or physical realization of an exclusive event is established.

An analytic next test follows from the same recurrence: with zero
initial memory, a finite time-reversed loading profile
(a_j=A c^{N-1-j}) puts the fraction (1-c^{2N}) of its input energy
in the transverse memory, leaving fraction (c^{2N}) in prior
radiation. This suggests an exact controlled limit to test. No
such limit or energy-optimality theorem is claimed as kernel checked
in this module.

## Verification

Thirteen new endpoints passed the targeted Lean 4.35.0 check on the
verified Phase 3.0177 archive and prior Response port and reserve
modules. Only `propext` and `Quot.sound` occur. This is a new
module, not a replacement of the reserve module. No full build or
physical event law was assumed.
