# CNNA: Regional observation, protected records, and silent correction

This staged research delivery contains the complete and unchanged CNNA 3.0159 source baseline plus three additional Lean modules in `FORMALIZATION/Phase3_0160`. It is not a new canonical production release. The upstream source archive was verified against SHA-256 `fb9ff174ee70749d43a28bc1f11dfa36583fcca0326383cf0f6f4e8cec8166f4`. No dependency on Mathlib, classical choice, an observation instrument, physical time, or an event law is introduced.

## Results and scope

- **Regional state.** The snapshot comprises the actual two original cut vectors, all signed coordinates of both storage banks, and the total energy. Two fully cut- and bank-dark initial states of unit energy have exactly the same snapshot. Under the existing step their left and right weights are exchanged: `(4/9,1/9)` versus `(1/9,4/9)`. Consequently even the next left energy cannot be a function of that snapshot on normalized states.
- **Autonomous quotient.** Equality of all future snapshots under the fixed actual primitive response step is the coarsest step-invariant equivalence that preserves the snapshot. Its quotient carries a well-defined inherited step and readout. This is an exact organizational result, not a finite regional state or an accessible oracle of future information.
- **Protected records.** Adding any scalar multiple of either actual stored mark leaves every positive-delay mouth amplitude unchanged, and also leaves the registered energy of any finite cut-dark effect list unchanged. This rules out feedback from those marks for this fixed step, not for all primitive response words or new couplings. The separate arbitrary-horizon counterexample uses the bank history only, without an assertion of original-cut darkness at arbitrary horizons.
- **Silent correction.** On the actual carrier the correction cancels the original cuts whenever its finite shadow matches minus their sum. It changes no future mouth amplitude under the stated silence certificate. The four named escape probes and their corrected images are dark in both banks, and the corrected images are silent at every positive future mouth. The numerical invertibility and bound for the native 16-entry response matrix remain separate obligations; no infinite synthesis, infinite minimality or event selection theorem is claimed.

## Verify

Run the upstream `CNNA_Phase_3.0159/run_0159.sh` through the 3.0158 integration stage. The unmodified 3.0159 isolated delta can then stop in `GenesisSilentCorrection.lean`: the empty-list proof rewrites one occurrence but does not reduce the other. The actual error is retained under `VALIDATION`. The included proof-only patch supplies an explicit `change`; definitions and statements are unchanged.

Run `VERIFY_ON_0159_HOST.sh <staged-worktree-with-3.0158-integration> <new-output-directory>`. The helper applies the proof fix to an isolated copy, replays the four 3.0159 modules, and checks the three new modules. It does not modify the source release or its registry. The included logs record the independent targeted Lean run and axiom checks, not a new full Lake build.
