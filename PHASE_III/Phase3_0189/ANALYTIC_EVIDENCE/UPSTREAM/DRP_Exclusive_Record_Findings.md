# A conditional no-go for selecting a single Ω-Response record

## Exact statement and scope

Take one fixed additive global Response evolution, fixed regional readout projectors, and a coherent source class containing the sums of calibrated inputs. Suppose two distinct pure inputs at a common readout stage write in opposite registers, each with a nonzero record and no record in the other register. Then their coherent sum has both regional records nonzero. Its left record is exactly the first input's left vector; its right record is exactly the second input's right vector. The two regional equations contain no term that could cancel either calibrated record. An evolution preserving these records cannot make that sum write only one of them by waiting.

Thus global linear dynamics, an exclusive-record definition of a single event, and nontrivial calibration in more than one channel are jointly incompatible on a source class admitting coherent superpositions. The theorem does not require finite dimensions, a tensor factorization, probabilities, an observer, a physical time variable, or a restriction of global Ω to a single arity.

## Native, persistent, equal-energy counterexample

Apply the established source-only calibration and the same autonomous binary–ternary Response round. Both registers start blank, and the same round is applied regardless of the incoming coefficients. The incident energy and the fixed disjoint register energies from round four onward are
$$
E_{in}=G(a^2+b^2),\qquad (E_L,E_R)=G(a^2,b^2),\qquad G=3033/2048.
$$
The rational gain is a separate exact scalar check. The Lean interface proves the two fixed-cut values, their completeness, the native nonzero gain and the same-energy counterexample.

At the same incident energy, the preparation with coefficients `(1,0)` yields `(G,0)`, while `(3/5,4/5)` yields `(9G/25,16G/25)` at *every* later stage. “Count every nonzero register” gives two labels on the second preparation. “Count only a register holding the whole assigned incident energy” gives none there. Both are statements about these specific definitions of counting, not statements about the number of physical clicks. The calibrated source span contains actual coherent sums of the two source vectors and is not a family of statistical mixtures.

## No purely symmetric local tie-break and no quadratic sharp recoding

At the balanced nonzero input the two readout energies coincide. Applying the same scalar predicate to each yields either two acceptances or none, even without monotonicity of the predicate. A deterministic selector on the two energies that commutes with swapping the labels is impossible there: the energy pair is fixed, but no Boolean label is fixed by the swap. This is a symmetry of the energy data, not a claim that the full Ω-state or the full apparatus is invariant under that swap.

A separate obstruction applies even without label symmetry: a putative outcome energy effect must take only zero or the whole energy in order to encode a deterministic sharp result. An effect with the quadratic parallelogram law and pure-channel calibration would assign to the two inputs with coordinates `(1,2)` and `(1,-2)` a total first-channel effect of `2G`. Both inputs individually have energy `5G`; if both effects were sharp their sum could only be `0`, `5G` or `10G`. Therefore at least one must fail sharpness. The Lean theorem states only the two calibration hypotheses and the required parallelogram instance. In particular it does not demand that a realized stochastic sample itself be a quadratic form.

## Boundary of the result

This closes exclusive record formation under the stated assumptions, not all event theories. A stochastic draw from effects, a deterministic tie-break with additional information, or a different detector dynamics with a derived nonadditive selection mechanism are not ruled out. They change distinct hypotheses, and the latter two cannot be inferred merely from persistent quadratic readouts. Adding a coordinate bias or a threshold explicitly is not the same as deriving its physical relevance. DRP formulated as a claim about ensemble mean rates is also not disproved by two nonzero effects on a pure input.

## No uniform error margin for a calibrated deterministic tie-break

There is a separate robustness problem even for an asymmetric deterministic selector. Along the fixed-energy rational path
$$
(a(t),b(t))=\left(\frac{1-t^2}{1+t^2},\frac{2t}{1+t^2}\right),\qquad t\in[0,1]\cap\mathbb Q,
$$
the endpoints are the two distinct pure calibrations. On every rational mesh (t_j=j/m) there is an adjacent pair whose labels differ. This finite-chain step is kernel-checked on intrinsic path numbers. The analytic estimate (|a(t)-a(s)|\leq4|t-s|) follows by subtracting the fractions, since (s+t\leq2); hence the change in either resolved energy is at most (8G/m) between adjacent mesh points. The report's error statement is therefore **no positive uniform discrimination margin**, not the claim that every fixed pair stays indistinguishable as its certified errors tend to zero.

## Verification

Eleven named results checked with Lean 4.35.0 against archive 3.0177 and the previously checked source-calibration overlay. Ten use only `propext` and `Quot.sound`; finite-chain label change has no axiom dependencies. No Mathlib or classical choice. The report from 3.0188 was reviewed; neither integration into 3.0188 nor a full project build was run. The local recursion-depth setting is 8192; the arithmetic decisions use kernel evaluation, not native decision.
