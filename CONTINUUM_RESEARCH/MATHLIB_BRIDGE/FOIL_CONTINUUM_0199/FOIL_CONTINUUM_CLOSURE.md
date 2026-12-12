# CNNA 3.0199: exact angle comparison and the oriented continuum flow

## Verified scope

Five detached Lean files were checked against the SHA-256 verified 3.0199 review archive
252f34f8f604e640e1ef19cf24e7af9c7092438090b6129b5e3a09849ca31da3.
The supplied Phase3_0199 host patch was verified and applied in the scratch copy: its
GenesisFoilExactComparison source has SHA-256
1acad4527b4f8b275b96b669946fd20eeda38c671bbe718f3f63cb2f73f62f37.
The relevant native dependencies, patched ExactComparison, AdjacentTransport, and the
existing Bridge.NumberEvaluation and Bridge.RealEvaluation were checked for this run.
No full project build, project source replacement or production integration is claimed.

The boundary is intentional: FoilNativeFlow has no Mathlib or classical choice.
The remaining four files live on the existing optional classical comparison side
(Lean and Mathlib 4.35.0). Their proof terms use the classical real-number interface;
they are not an upgrade of the axioms of the constructive core. The finite comparison
algorithm itself remains the original native Boolean algorithm.

## 1. Angle equivalence

FoilAngleBridge.native_winkel_equivalence_read verifies the original algorithm
ffFoilSturmBelow, on the readout of the actual positive-round R235 Response orbit.
It is true exactly when arccos(a)/pi is below the supplied rational threshold.
Here a is the classical real evaluation of that Response coordinate, and the
threshold is the numerator divided by the successor of denPred. The formula
uses the principal angle in (0,pi), not an oriented circle argument.

The proof translates the native TreeZ recurrence and sign test via the existing
integer evaluation, uses native parity/nonzero evidence, checks the exact sine
representation of the sequence, and counts one half-turn crossing precisely
when successive signs differ. With d terms there are d-1 comparisons; the
resulting count is floor(d*phi/pi). This is a kernel theorem, not a numerical
test. The native algorithm applies to positive rotation rounds; the initial
angle is zero and can be compared directly. No claim is made for arbitrary
constructive real thresholds or for detector event generation.

## 2. Continuous limit

FoilNativeFlow links the native adjacent response powers to the transported
0199 charts using the existing R240 exact matrix law. The adjacent arity p=n+2
has lambda=(p-1)/p^3. The actual one-step rotation in the (e,J e) frame evaluates
to exp(i*(pi-2*arcsin(sqrt(lambda)))). With m=floor(p*t/4), the even powers
therefore converge to exp(-i*t), for each fixed t>=0. The sign is verified,
with a separate pi/2 control excluding the opposite sign.

FoilFlowBridge.transported_energy_limit proves convergence of the actual
transported Response states in squared energy distance on one fixed target
Omega plane, for any allowed family of anchor children and any fixed initial
two-mode coordinate. The limit has a continuous real-parameter group law, with
forward-time limit exp(-tJ). The parameters p and the clock scaling are explicit:
this does not derive a physical clock, prove global operator convergence on the
entire Response carrier, or identify an independent regional readout with the
chart. It also does not imply event selection or any Born rule.

## Replay

Put the five new Lean files together. Prepare the patched 3.0199 modules (including
GenesisFoilExactComparison and GenesisFoilAdjacentTransport), the existing
classical number-evaluation bridge, and Lean/Mathlib 4.35.0. Export their olean
directories in LEAN_PATH. Run FoilContinuumCheck.sh with a writable output
directory. Audited public results: 20; the three native ones have no
Classical.choice, and the classical ones report only standard Lean real-number
axioms.
