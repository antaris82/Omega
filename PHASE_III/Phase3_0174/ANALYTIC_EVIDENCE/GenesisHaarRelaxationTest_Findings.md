# Resolved Haar-population relaxation test (CNNA 3.0173)

## Actual step and invariant matching

The test reuses the primitive five-reflection word from Phase 3.0104: the fixed binary base and the senary partner at word 00. The word is an involutive global energy isometry; at each word endpoint the binary sector is invariant. The index counts repeated applications of this word, not physical time. No resetting, bath state, tensor product, stochastic law, or fitted temperature is assumed.

Let e0 and e1 be the actual normalized binary Haar modes at the parent and its zero child. The two preparations used are x=e0 and y=W e0. The source derives the exact vector equality y=-(3/5)e0+(4/5)e1 from the existing R249 ancestor direction and the R247 spectral projections. The two preparations are members of the same orbit, offset by one application. Consequently they agree on **every** invariant of this W, not just energy. This is a counterexample to convergence of all admissible same-invariant preparations for this W if both preparations are allowed. It is not a claim about a distinct fixed Hamiltonian or a preparation class that excludes one of these states.

## Exact readout result

Both preparations have unit response energy. The resolved readouts are energies at the actual binary shell projections, not illustrative coordinate populations. Their pairs alternate between (1,0) and (9/25,16/25), in opposite order for the two preparations. Their sum is 1 in every round, while the child-shell readouts differ by 16/25 in every round. A native convergence theorem rules out a common limit for that resolved readout. This neither excludes convergence under another mixed-arity dynamics nor rules out time-averaged equilibrium of this word.

The squared forward and backward **one-step** Haar transfer coefficients are exactly equal and positive. As entries of a population comparator, this satisfies the equal-weight balance equation for the pair; it does not license Markov iteration of the squared coefficients. This gives a concrete test against mistaking apparent balance of an entry table for dynamical thermalization.

## Next detector-environment test

The failure occurs before asking for a temperature or comparing two independent transitions. For a future positive candidate with independently calibrated gaps in the ratio 1:2, a common factor r at the smaller gap would require k_up,1=r k_down,1 and k_up,2=r² k_down,2. The Lean module checks the resulting factor-free equality k_up,2 k_down,1²=k_down,2 k_up,1². No rates or gaps are assigned to the present word, and the criterion is only a comparison when positive effective rates have actually been derived.

Prioritize a same-carrier mixed-arity coupling with a nontrivial exterior return, use its exact memory identity before any autonomous population approximation, and test at least two resolved readouts. Distinguish cancellation of coherence, convergence of occupations, stationary influx, and balance between different gaps. The detector environment must alter the dynamics to pass this test; enlarging the unobserved part of the carrier alone establishes none of these.

Targeted standalone Lean 4.35.0 validation; see accompanying log. No full-project integration or build is claimed.
