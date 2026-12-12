# Positive two-channel stationary Response law

The existing binary–ternary Ω cell and its fixed phase analyzer realize all the algebraic DRP conditions on **mean energy responses** of a restricted two-mode source. This does not identify those mean responses with rates of discrete detection events.

## Native connection from operation to measurement

Drive the actual cell using a finite inlet train and use the same autonomous step for the entire horizon. The real output is a bank of emitted amplitudes on orthogonal ages. The age-one tail cut, nested in the binary outlet, extracts the entire bank at termination; it removes the current mouth and the ternary transverse memory. No boundary sampling convention is needed to remove these terms. The phase analyzer already in Phase 3.0176 uses the energy of the half-sum and half-difference of the bank with its one-age shift. The new native proof identifies its two outputs on the actual bank, including both endpoints:
[
  F_+(b)=	frac12left(sum_i b_i^2 + sum_i b_i b_{i+1}ight),qquad
  F_-(b)=	frac12left(sum_i b_i^2 - sum_i b_i b_{i+1}ight).
]
They are nonnegative and total the energy carried by the emitted bank. The age order in the bank reverses chronological order; both quadratic forms are invariant under reversal. These two positive forms are not asserted to be disjoint sharp events in each slot.

## Two-mode stationary law

Write the incident amplitude as (a+d(-1)^j). The real amplitudes (a,d) specify the constant and alternating components, not two presumed particles. In the actual cell's scalar coordinates,
[
  h_{j+1}=a_j-	frac34 h_j,qquad
  b_j=-	frac34 a_j-	frac7{16}h_j.
]
At the stationary initial memory (h_*=4a/7-4d), the output is (b_j=-a+d(-1)^j) exactly. For any even horizon (Nge2), the complete analyzer (with both end terms) gives
[
  F_+(N)=(N-1)a^2+	frac12(a^2+d^2),quad
  F_-(N)=(N-1)d^2+	frac12(a^2+d^2).
]
Thus the mean energy rates are (a^2,d^2), and their sum is the source intensity averaged over a period, (a^2+d^2).

For a mixture, use the unnormalized source moment (M=sum_j w_j(a_j,d_j)(a_j,d_j)^{\mathsf T}), with (w_jge0). The rates are (M_{11}) and (M_{22}). They are positive, additive, positively homogeneous, and sum to `tr M`; both are nonzero on suitable sources, and the off-diagonal moment is irrelevant to these stationary rates. The diagonal response law is therefore determined by the two actual analyzer outputs, not proposed as a measurement postulate. Only this two-mode source family is covered. The two effects have matrix representatives diag(1,0) and diag(0,1) on that source model.

## Independence of finite initial memory (analytical)

For a fixed starting memory (h_0) instead of (h_*), the exact output perturbation is (e_j=-(7/16)(h_0-h_*)(-3/4)^j). Hence its finite train has (ell^1)-norm at most (4D), where (D=(7/16)|h_0-h_*|), and sup norm at most (D). Each analyzer is a half-sum or half-difference with a shift, using zero padding at the ends. Its perturbation (ell^1)-norm is still at most (4D) and its sup norm at most (D). The settled analyzer amplitude has sup norm at most (|a|+|d|). The change of either quadratic output is therefore at most (4D[2(|a|+|d|)+D]), independently of the horizon. Dividing by the horizon yields the same limiting rates for every fixed (h_0). This estimate is analytical, not a Lean theorem in this delivery. No infinite flat train is an actual finite-energy state; every finite horizon is obtained with its own finite preparation.

## What remains to prove for the DRP

Neumaier and Stör use actual mean **event** rates, not energy readouts; see [§4.3–4.4](https://www.mdpi.com/1099-4300/28/11/1265). A further theorem must construct stable entries, give a noncircular count and show that the long-run count agrees, after calibration, with the two derived energy rates. Neither the existence of positive effects nor this calculation assumes that such counts already obey Born statistics. Nor does it require a detector reset.

## Validation

- Lean 4.35.0, SHA-256 verified 3.0177 archive, with the previously delivered `GenesisDRPStationaryPort`, `GenesisMixedRecord` and `GenesisRecordAperture` overlays. Targeted phase-analyzer dependency check: 35 rebuilt, 1,033 source-matched caches. No full build.
- `GenesisDRPTwoChannel.lean`: seven audited results on the named Ω carrier, only `propext` and `Quot.sound`.
- `GenesisDRPTwoChannelScalar.lean`: nine audited exact rational results reusing the detached `GenesisDRPStationaryScalar` module, Lean Std only. Its `grind` proofs use `Classical.choice`; the native module does not import it. The finite boundary formula is checked. Identification of the limiting rates from that formula is elementary real analysis and is not formalized here.
