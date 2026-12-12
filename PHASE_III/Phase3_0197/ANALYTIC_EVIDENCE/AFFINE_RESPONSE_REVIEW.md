# Fixed Ω-response cannot generate the signed product slot

## Input contract

Use the actual completed Ω response carrier. Two modes of one child carry a single source, a distinct child carries the same marked rest cell in all preparations, and a third child carries the same ready bank. The four source amplitudes are `(1,0), (-1,0), (0,1), (0,-1)`. The sign is relative to the unchanged common background, not a change of global sign. The result requires that all four source preparations with this common background are admissible.

The proposed product controller is the previously constructed state-dependent `ffWordBankControl` with stages `[true,true]`. It uses the same source twice. The signed readout of the bank's head is exactly `a*a` on these actual child modes. This is a fixed signed probe on the bank, not a positive effect, an event count, or a conditional normalization.

## Exact obstruction

For any single `R181ResponseExpr` shared by all preparations and a fixed signed probe, the observed value is affine in the source amplitudes: `f(a,b)=k+a*l+b*r`. Both backgrounds are allowed to contribute to the offset. Therefore
`f(1,0)+f(-1,0)=f(0,1)+f(0,-1)`.
A scaled product head would give `(g,g,0,0)` in this order; the identity forces `g=0`. No global isometry hypothesis, energy budget, bounds on word length, or conditions on the rest of the output are required.

The obstruction is stronger than an attenuation bound for only two selected inputs. It concerns a common fixed real-linear response and a linear signed slot readout. It does not exclude matching positive energies only or selectively normalized responses.

Analytic corollary (not a kernel endpoint): if all four signed values are within `epsilon` of the proposed profile, the equal-sums identity gives `2|g| <= 4 epsilon`. Thus even a source-independent sequence of responses, with arbitrarily long words, cannot converge at just these four probes to the nonzero scaled profile. The same argument applies to any pointwise limit of the four scalar readings; it does not depend on assuming strong operator convergence.

## What remains open

A native formula for a state-dependent controller is not the same as a primitive synthesis of the controller. A regional description may become nonlinear by conditioning or normalization even when the global operation remains linear. Such a normalized quantity is not the unconditional signed bank read tested here, and yields no single-event rule on its own. If the goal is the full unconditioned signed product controller on these common preparations, some premise must change: a derived state-dependent routing rule, a non-affine joint preparation or a change of readout. This result does not decide which, if any, is selected by Genesis.

## Verification

Lean 4.35.0, isolated against the SHA-256 verified 3.0195 archive (`12d9c44a74c257749152f2de31b033fb3e7a6b26a0141a19e49e22e00f767282`). Detached dependencies `GenesisDRPPolynomialBudget.lean` and `GenesisDRPWordBank.lean` were rebuilt. Six public endpoints passed; the audit reports only `propext` and `Quot.sound`. No production merge or full build.
