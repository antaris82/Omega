# A rigidity theorem for calibrated mean detection weights

The preceding test showed that counting occupied records does not define an affine mean rate on source second moments. This test takes the positive direction: if a mechanism does supply a nonnegative mean rate linear in those moments, what must its calibrated rate be?

## Assumptions and conclusion

Consider the actual two-dimensional calibrated Ω-source span (x(a,b)=au+bv), in the native `TreeR QStar` carrier. A homogeneous linear functional on the unnormalized real second-moment matrix of this span has the form
$$
r(a,b)=k a^2+ell ab+m b^2 .
$$
The theorem takes this coefficient description as an explicit hypothesis, not a derived statistical law. Its domain contains all (a,b), including the exact test vectors below. If (r) is nonnegative on this source class and the `v` calibration is dark, then (m=0). Testing ((a,b)=(ell,-(k+1))) gives (-ell^2); nonnegativity forces (ell=0), constructively, without deciding exact real equality or taking a square root.

For complementary calibration with one common reference rate (gamma), the two mean weights are therefore uniquely (gamma a^2,gamma b^2); these formulas also satisfy the hypotheses for (gammage0). The actual native register weights ((G a^2,G b^2)) agree up to the single scale: the kernel theorem states (G r_j=gamma E_j), without division by a real of unspecified sign. No event sampler was introduced. If the calibrations have different nonzero rates, the one-dark theorem applies to each separately with its own normalization.

## Imperfect calibration: necessary and sufficient test

For (k>0), nonnegativity on the whole calibrated source span is **equivalent** to (ell^2le4km). A single test input ((-ell,2k)) gives necessity. Sufficiency uses the identity
$$
4k,r(a,b)=(2ka+ell b)^2+(4km-ell^2)b^2 .
$$
Thus if an independent microscopic detector model predicts a wrong-channel mean (m>0), its possible phase-sensitive mean correction is limited by the actual calibration leakage. At zero leakage, the coherent cross term is not an adjustable rate parameter.

## Boundary

This is a conditional existence and uniqueness result for mean weights, not the physical DRP. Linearity in the second moments, positivity on the mixed source span, a common calibration, and the conversion to counts per unit physical time must still be justified for an actual detection process. There is no derivation of single outcomes, independence, a source ensemble, or a stationary event law. Normalized one-trial probabilities require their own normalization premise.

The same calibrated identities are kernel-checked for arbitrary finite weighted source lists by direct summation. Nonnegative weights summing to one give the intended ensemble interpretation, but those weights are input data, not a law derived by the theorem.

## Verification

Eight named statements checked with Lean 4.35.0 against archive 3.0177 and the already checked source-calibration, exclusive-record, and rate-identifiability overlay. Only `propext` and `Quot.sound` occur. No Mathlib, classical choice, division by a real of unspecified sign, or whole-project build. The current 3.0188 report was checked for context, not rebuilt.
