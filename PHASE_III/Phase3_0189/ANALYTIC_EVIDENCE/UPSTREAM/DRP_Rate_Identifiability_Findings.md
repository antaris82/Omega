# What the quadratic Response fixes, and what it cannot count

## Native test: equal second moments, different counts of occupied registers

Use the same calibrated binary–ternary Response interaction and the same two protected registers, initially blank. Let (u,v) be the actual orthogonal source preparations that separately address the registers, of equal energy (G). A source with coefficients ((a,b)) is the coherent vector (au+bv), not an instruction to select a source statistically. The two fixed register energies from the fourth round onward are (G a^2,G b^2).

Compare uniform weights on two finite preparation lists:

- **Axis ensemble:** (u,u,v,v).
- **Coherent ensemble:** coefficient pairs ((3/5,4/5),(3/5,-4/5),(4/5,3/5),(4/5,-3/5)).

Every preparation has energy (G). The complete matrix of source second moments on the two-dimensional span is the same in both ensembles: diagonal entries (1/2,1/2), cross entry zero. The Lean proof also tests the entire global source carrier: for arbitrary test vectors (z,w), both ensembles give the same average of (langle z,xanglelangle w,xangle). Thus every homogeneous quadratic form on that span gives the same mean; this includes fixed quadratic output tests obtained through a common linear evolution. The signed first moments of the original lists are not asserted equal. Averaging each list also over the overall sign would make both signed first moments zero without changing any quadratic or occupancy statement.

Both fixed detector registers therefore have mean energy (G/2) in **both** ensembles at every checked or later round. Nonetheless, “count every occupied protected register” counts exactly one per trial in the first ensemble and two per trial in the second. Its mean is therefore not a function of even the full second moments. The nonlinear test for nonzero record support cannot be substituted for an affine detector rate. This finite-ensemble result does not assume that independent runs or their weights have arisen from autonomous Ω dynamics.

## Positive compatibility, not a derivation of an event law

For an example with source coefficients ((3/5,4/5)), the native normalized energy weights are (9/25,16/25). Both of the following external one-label sequences realize these frequencies exactly: nine lefts followed by sixteen rights; or nine left-right pairs followed by seven rights. Repeat either as a cycle and put uniform weight on its 25 possible starting phases. Cyclic translation permutes that phase ensemble, so it is stationary. Per-step label probabilities and long-run mean counts agree, but the probabilities of repeating the last label are (23/25) and (7/25), respectively. The finite counts are checked in Lean; the exact rational script also checks every cyclic shift.

This constructs two distinct stationary one-event-per-slot **comparison laws** compatible with the same normalized energy weights. A period cell is a comparison clock; the uniform phase ensemble and its label rule are additional choices. No autonomous detector mechanism, time law, iid assumption, or physical count is supplied by the code. Likewise an efficiency or rate per physical time has not been derived.

## Proof obligation isolated by the split

A DRP for mean counts remains possible. An additional mechanism must justify a count that is affine, or approximately affine with a controlled error, in the intended statistical source description. It cannot simply be the presence of protected Response energy. Even after establishing the mean relation, an extra condition is needed to determine timing, correlations, or individual runs. The native calculation and the external cycle examples make these two proof obligations separate.

A universal predictor using only these second moments has worst-case absolute error at least (1/2) in the mean number of occupied records per trial: it must predict the same number for certified means 1 and 2. This bound is a scalar consequence of the exact native counterexample, not a claim about physical detection rates.

## Verification

Seven native results checked with Lean 4.35.0 against archive 3.0177 and the existing calibrated-source and exclusive-record overlay. Two finite comparison certificates use only Lean Init and no axioms; they are not imports into the native Response module. No Mathlib, classical choice, or full-project build. The 3.0188 report was reviewed, not rebuilt.
