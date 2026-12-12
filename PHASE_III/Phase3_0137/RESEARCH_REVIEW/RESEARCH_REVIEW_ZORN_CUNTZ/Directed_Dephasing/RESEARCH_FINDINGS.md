# CNNA 3.0136: exact dephasing with directed escape and no reset

**Scope.** Independent analytic continuation on the named Ω Response energy Hilbert carrier, using the checksum-verified 3.0136 HarmonicMixing archive. The interacting gate is the actual primitive BoxAt word of Phase 3.0133. The global step also uses the existing Ω translation and a specified finite-rank rotation. No Lean additions, production changes, physical event law, or preferred arity.

## 1. Why the earlier recurrent box was not enough

At a marked side root let e be the actual normalized binary root Haar mode, E its shell projection, and Q the specified inner ternary cut of BoxWrite. The established overlap is λ=⟨e,Qe⟩=1/8. Set r=(Qe−λe)/sqrt(λ(1−λ)); this is the actual normalized response complement, orthogonal to e. The original four-reflection word W=R_Q R_E acts on (e,r) as the rotation

    W e = c e + s r,     W r = −s e + c r,
    c = −3/4,           s = √7/4.

This is p3dot_box_word and p3dot_box_overlap in the exact carrier. Twobox supplies rebase and exterior identity. Repeating W alone keeps the same complement and brings its amplitude back. The next calculation removes that return by transporting the complement, not by dropping it.

## 2. A fixed globally reversible step inside the enlarged Response algebra

Use two actual side lanes, with first labels 1 and 3, at every longitudinal mark j∈Z. At each lane root take a rebased copy (e_(j,l),r_(j,l)) of the very same pair. The two lanes and distinct bases have disjoint macro-sector edge supports, by side descent and distinct first labels or bases; together these vectors are orthonormal. Every such vector is in the q=4 harmonic Response sector, since its selected ternary (or binary) conserved flow is extended by zero to the other selected labels of the q=4 carrier. The choice q=4 here is only to keep both test lanes on one actual harmonic carrier. The given translation U sends every pair at j to the pair at j+1.

Define T as the direct sum of two finite real quarter-turns, one per lane:

    T e_(1,l)=e_(0,l),    T e_(0,l)=−e_(1,l),

and identity on their orthogonal complement. T−I has finite rank, so T belongs to the norm Response algebra in the prior compatible classical realization where the compact ideal is contained. Put F=TU. It fixes both initial e_(0,l) and sends every residual r_(j,l) to r_(j+1,l). In the e lanes it bypasses the held e_(0,l) rather than destroying it. T is a specified algebraic gate; no exact finite primitive-word certificate for it is claimed.

Let W act only at base 0 of lane 3, the actual four-reflection BoxAt word there. Keep W and F fixed and iterate the single global unitary L=F W. Exterior identity for W gives, for n≥0,

    L^n e_(0,1) = e_(0,1),
    L^n e_(0,3) = c^n e_(0,3) + s Σ_(j=1)^n c^(n−j) r_(j,3).

Hence the outgoing complement is orthogonal at each distinct longitudinal base and is never seen again by the local box in a forward run. There is no physical reset, no fresh independent bath introduced, and no changing global unitary.

More explicitly, P onto span(e_(0,1),e_(0,3)), Q_sys=I−P, and blocks A=P L P, B=P L Q_sys, C=Q_sys L P, D=Q_sys L Q_sys satisfy

    A=diag(1,c),  C e_(0,3)=s r_(1,3),  B D^k C=0 for every k≥0.

The last identity follows from D^k r_(1,3)=r_(k+1,3) and B r_(k+1,3)=0. Thus the exact `cnnaMemory_exact_eliminate` memory kernel vanishes on the selected input shell for this *combined* step. The initial-complement forcing can still be nonzero for different preparations, e.g. r_(0,3) returns −s e_(0,3) in one step. The no-return statement is about emitted information, not about arbitrary previously incoming states.

## 3. Exact dephasing, with a fixed detector and no increasing observation resolution

The forward invariant bank is the closed span of the two e modes at j=0 and the two residual lanes at j≥1. Its explicit orthonormal coordinates identify it isometrically with C²⊗ℓ²(N₀): the first component is the lane; record index 0 is e and positive record indices are r. This factorization is on a proved subspace of the existing carrier, not assumed for global Ω. On the prepared 2D input with record index 0, tracing out the record coordinate after n applications gives

    ρ ↦ [[ρ_11, c^n ρ_13], [c^n ρ_31, ρ_33]].

The derivation is the overlap of the two conditional record states, equal to c^n; both record states are normalized and all lost contrast is still in the global vector. These maps compose exactly on the prepared logical states. Their fixed states are all diagonal density matrices, not a selected Gibbs state. For a balanced pure logical input the reduced entropy is h₂((1+|c|^n)/2), while global entropy is zero.

There is also a fixed, actual regional readout of the two alternatives: the ternary spine cut at mark 0. For every j≥0, it fixes the carrier of the lane with first label 1 and annihilates the lane with first label 3. In the first case this is anchor nesting (the side macro itself is ternary); in the second the label is not admitted on any selected path, so the selected edge sets are disjoint. The cut reads the logical populations for all n, but by itself has no phase sensitivity. The fixed finite-rank cross-shell effects X=|e_(0,1)><e_(0,3)|+adjoint, and its imaginary quadrature in the compatible complex algebra, recover the two logical coherences on the reachable family: the dark lane never emits a residual, so no additional readout at later bases is needed. They belong to the norm algebra via its compact ideal, not to the single ternary detector by fiat.

A second fixed, actual detector independently reads the outward energy transfer. Use the quaternary spine cut at mark 1. Its selected edge sets are disjoint from both j=0 shells, and it fixes both residual lanes at j≥1 by anchor nesting (first labels 1 and 3 are both admitted). On the prepared dynamics it therefore reads ρ_33[1−(9/16)^n], with successive energy increments ρ_33(7/16)(9/16)^(n−1) at n≥1. No primitive coordinate-cut effect was substituted for it. No single-event law follows from these energy weights.

Thus the growing number of outgoing records does **not** require growing resolution to see dephasing, in contrast to the full word-prefix branch channel of the previous report. The chosen observers represent different levels: a true regional pointer effect, fixed algebraic phase witnesses, and exact global coherence.

## 4. Controlled and uncontrolled choices

- All initialized and evolved test vectors are actual harmonic Response vectors. The previous parity-preparation obstruction does not apply; this is a different channel from Cuntz mixing.
- A genuinely primitive interaction supplies the coupling coefficient c; adding the existing directed transport and the compact holding gate changes the feedback. They are each reversible. The preparation and selection of their composition are not derivations of the uniquely realized physical dynamics.
- The step lies in the enlarged norm algebra B=C*(regional Response algebra,U). On the phase-circle quotients from 3.0133, each off-spine sector projection evaluates to zero, so the four-reflection W has scalar image +1. T has image +1 since T−I is compact. Thus L has the same circle image as U, of winding number one. There is no bounded self-adjoint logarithm or norm-continuous unitary path from I to L **in B**, although the finite gate T itself has a bounded skew rotation generator. This uses the prior analytic quotient identification, not an unrestricted Hamiltonian obstruction.
- A small nonzero return path changes the exact result. For approximate gates, the elementary telescoping estimate gives ≤nδ in operator norm for n steps when the per-step error is ≤δ; it does not certify stability as n grows. The direct next test is a return-kernel estimate for substitutes of the holding gate under actual primitive constraints, or a mechanism forcing the output direction without fixing the schedule by hand.

No extra equilibrium or temperature scale is introduced. This is a fixed-step, no-reset mechanism for dephasing and a persistent regional bit, not a derivation of thermal mixing.
