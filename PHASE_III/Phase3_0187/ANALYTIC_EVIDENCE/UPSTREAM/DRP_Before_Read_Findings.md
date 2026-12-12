# The Ω box test before readout

## Question

Separate three statements on the actual named Response carrier:
1. The source leaves a spatially resolved signal before an observer reads anything.
2. That signal determines the later register using only separate regional observations.
3. Exactly one detector event occurs.

The new theorem proves existence for the first, disproves the second for a precise class of observations in this construction, and does not assert the third.

## Native calculation

Start with the orthogonal calibrated inlet sources of `GenesisDRPSourceCalibration`. Let the existing mixed-arity response step act alone for six steps. There is no register writer in this evolution, and no reset, intermediate readout, or time-dependent gate occurs. On the named Ω carrier the final mouth, transverse reserve and inlet vanish. With c the actual port coefficient, the entire state lies in the four genuine outgoing Haar modes of ages 1, 2, 3 and 4, with coefficients
`(-c(α−β), -c(α+β), c³(α−β), c³(α+β))`.
Both senary register projections vanish identically at this stage.

The native depth-three aperture extracts the two youngest modes. Within this aperture the existing depth-two projection and its relative complement define the two orthogonal boxes; no artificial partitions of vector coordinates are necessary. Their split is orthogonal and reconstructs the aperture state. These are geometric shells on one Ω branch, not physical boxes in a constructed spacetime. The projection in the proof is an observable, not an assumed intermediate intervention.

For the two basis sources the projected box vectors differ by a sign in the first box and are exactly equal in the second. Hence every collection of sign-even probes applied separately to the two box vectors returns the same data. The quantifier covers arbitrary output types, so it includes a whole family of quadratic observables at once, not only one energy readout. It does not cover coherent cross-box recombination, an additional phase reference, other regions, or preparation histories. In particular this is exact equality on the stated local data, not a numerical resolution problem.

Next, apply the same existing writer to the full Ω state, without first cutting it. The younger pair is written into the two senary registers; the older pair is left exactly untouched. The two fixed register energies immediately after writing are
`2c² (α², β²)`.
For nonzero 2c² no function of the separate sign-even box observations can predict even the first register energy on the two basis inputs. The published code includes both the full-gate theorem (so an intermediate projection need not be physically performed) and a native nonfactorization theorem for the two young modes. For a coherent superposition with both coefficients nonzero the writer populates both registers. None of these facts identifies energy with a count or establishes a physical event.

## What this says about Einstein's boxes

The response field can already contain information relevant to the eventual outcome before anyone looks, without the information appearing as an already empty box. In this example the label is encoded in the relative sign of two supported regional profiles. The common later gate has access to that sign, while the two isolated local observation families do not. This is a counterexample to identifying “which register eventually responds?” with “which local box was already empty?” It is not a theorem that real box separation leaves those same correlations or that pre-existing localized records are impossible. Such a theorem would have to exhibit an earlier coupling that writes a different, stable record, and identify the observation algebra it belongs to. No collapse, particle, external observer, preferred clock, or DRP event process is postulated.

## Verification boundary

Eleven new named propositions checked with Lean 4.35.0 against the accessible 3.0177 source plus the upstream staged detector and source-calibration modules. The 3.0186 migration report and 3.0186a calibration report establish the newer project context, not a production build of this module; the corresponding migration archives were not available as Library files. The exact numerical check is separate from the symbolic root-carrier proofs. No primitive-word synthesis of the writer, infinite-horizon physical detector, or full production build is asserted.
