# Collective coupling from the Omega Response flags

Baseline: `CNNA_Phase_3.0163_ComplementSpectral_FullProject.zip`, SHA-256 `cc70ff7bc8eafdf7316e2a65c057674a1018c030af1e43e7fa9f76de9dcf41bb`. The finite proofs in `GenesisFlagCoupling.lean` use the named global Response completion and its native energy pairing. Lean stage zero means physical arity two. No primitive-tree metric is used.

## 1. Two inequivalent meanings of neighborhood

For proper elementary complement projectors, let D and E be neighbors when [D,E] is not zero as an operator. This relation uses only the represented complement family. Conjugation preserving that family preserves adjacency. It need not agree with overlap, rank, support distance, or metric proximity. Lean verifies a nonzero commutator on the actual one-edge Haar evaluation for every distinct pair of admissible arities on the same edge (unrestricted pin is obtained by the existing rebase covariance; the supplied witness uses the parent as pin). Thus each edge supports an infinite clique of distinct operator vertices. Distinctness follows from noncommutation.

The exact same-edge principal parameter for physical arities p<q is

    lambda(p,q) = (p-1)(q-p)/(p^2(q-1)).

Its squared Hilbert-Schmidt interaction is 2 lambda(1-lambda). At fixed p it increases strictly with q and approaches the strictly positive, unattained same-edge supremum 2 a(1-a), where a=(p-1)/p^2 <= 1/4. The increase follows from (q-p)/(q-1)=1-(p-1)/(q-1) and strict increase of t(1-t) on [0,1/2]. Every coupling threshold strictly below that limit retains infinitely many same-edge partners. This is not a classification of all neighbors, nor a statement about a threshold above that limit. The calculation uses the R249/R252 formula. An all-pairs graph construction cannot assume local finiteness, and a strongest-partner rule restricted to this same-edge upper-arity family has no maximizer.

## 2. A nontrivial collective form without pair weights

At each anchor u, retain the entire ordered flag of native sector projectors. Write

    A_(u,2) = P_2(u),
    A_(u,p) = P_p(u) - P_(p-1)(u)  (p>2).

The first cell is the anchor's smallest admissible sector, not a choice to discard higher arities. These are mutually orthogonal projections because the flag is nested. They are the unique orthogonal differences that telescope to the flag. The sector projectors themselves can be recovered from elementary complements by the sibling join in the baseline. This is an operator construction, not a claim that the resulting form or its implementation is a primitive reflection word.

For anchors u,v, combine the two full flags rather than summing over the redundant ancestor projections or over all complement pairs:

    Q_(u,v)(x) = sum_(p,q>=2) ||[A_(u,p), A_(v,q)] x||^2.

For finite rectangles let E(x)=<x,x>. The sum of the energies of A_(u,p)x is exactly E(P_m(u)x) for the corresponding last physical arity m. In one order,

    sum_(p,q) ||A_(u,p) A_(v,q) x||^2 <= E(x),

by applying the flag budget first to each A_(v,q)x and then to x. The other order has the same bound. The square of the norm of the difference of two vectors is at most twice the sum of their squared norms. Consequently every finite rectangle is positive and bounded by 4 E(x). The bound is uniform in both arity cutoffs and requires no weight, no trace and no averaging over arities. Finite forms are symmetric bilinear by the native pairing. No optimality claim is made for 4.

For an actual binary child v of u, take the normalized R249 one-edge evaluation x. On the first parent cell and first two child cells, the first commutator is zero by nesting, and the second is exactly [P_2(u),P_3(v)] on the entire carrier. Its energy on x is 7/64 (lambda=1/8), not to be confused with the squared Hilbert-Schmidt norm 7/32. This also supplies a lower bound for the full edge form on that witness, not a spectral lower bound on arbitrary states.

## 3. An unweighted family across all anchors at a cut

Analytical, on the compatible real Hilbert realization used in 3.0163. Grade Omega by the existing oriented edges, each increasing the longitudinal grade by one. Only the grade differences are relevant; no origin or physical clock is selected. Fix any grade h. The all-arity cones rooted at distinct nodes of grade h have disjoint edges, and this is also true at grade h+1. Therefore the projectors A_(u,p), taken jointly over all u of grade h and all p, are an orthogonal family on the same Response carrier (and likewise at h+1). Apply the same two-order estimate to these two families. For any finite selections of cells, the bound is still 4 E(x), independent of both the number of anchors and the arity cutoff. In particular

    Q_h(x) = sum_(u at grade h) sum_(v child of u) Q_(u,v)(x)

is well defined. Indeed non-parent pairs across these grades have disjoint cones and contribute zero. Each Q_h has a bounded positive representing operator, obtained by assembling the commutators as a bounded map into the Hilbert direct sum; its squared norm is Q_h. This construction needs neither an imposed finite cut width nor any arity-dependent numerical weight. The native finite proof is on individual anchor pairs. Native disjoint-anchor assembly, constructive completion and enumeration-independent limit are not claimed here.

The set of these forms is covariant under the already-constructed longitudinal Response transport (Lean verifies the finite rectangle covariance). Transport moves both anchors; fixed Q_h is not being asserted invariant under a shift. In general the structural symmetry group to study consists of energy isometries permuting the actual flag family and its incidences. Covariance for such a preserver is algebraic; the full normalizer is not classified. Fixing every elementary complement individually is much stronger: the verified baseline sibling-join/commutant reduction makes a real linear energy isometry with that property +I or -I.

For a compatible realization in which the full union of local Haar blocks is total, the common nullspace of the Q_h is zero: a vector in it is killed by all flag commutators along every edge; finite telescoping makes all [P_p(u),P_(p+1)(v)] kill it as well. The native angle readout implies orthogonality to each one-child ancestor evaluation, and these evaluations span each local Haar block. This is an analytical joint separation statement. It supplies neither a gap for one grade nor a uniform lower bound across the family.

## 4. Remaining questions

* The translation-invariant envelope sup_h Q_h is bounded but is not thereby a quadratic form. A single global quadratic sum over every grade needs a uniform inter-grade estimate, not the bound at each grade. No such bound, spectral gap, vacuum selection, symmetry breaking or physical mass is established here.
* The direct next test is a common response estimate on cross-grade reuse of a normalized Haar packet: prove a summable grade tail or construct true soft modes for this exact form. Do not copy the adjacent-arity weighted result of 3.0163 onto the flag form.
* The 16 escape-probe pairings, the right-cone induction and the full native realization of the previous adjacent-arity global form remain separate open work.
