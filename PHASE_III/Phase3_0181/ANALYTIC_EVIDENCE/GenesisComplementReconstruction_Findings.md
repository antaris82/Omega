# CNNA: Stability of the actual complement network

## Question from the 3.0180 report

Can two full complement reads on the global Ω-Response carrier determine a state uniquely but with an arbitrarily small lower reconstruction bound as arities, anchors, and depths vary? For the existing sector cuts of arity at least two, the answer is no.

## Exact result on the named carrier (Lean)

Write P_a for the existing regional projection and Q_a = I − P_a. The map x ↦ (Q_a x, Q_b x) is injective **if and only if** the two sector cuts are edge-disjoint (R251EdgeDisjoint).

* If the cuts overlap, the source of a shared edge is reachable in both selected word systems. Put a sector of the smaller arity at that source. This sector is below both cuts in OmegaHaarAnchorLE. Pick the actual nonzero single-letter R249 ancestor mode in this sector and rebase it to the common carrier. Both regional projections fix the mode, so both complement reads vanish.
* If the cuts are disjoint, x = P_a(Q_b x) + Q_a x. Orthogonality gives E(x) ≤ E(Q_a x) + E(Q_b x). The bound holds with the same coefficient 1 for every injective pair, independent of arity or depth. It is optimal: a nonzero vector fixed by P_a has Q_a x = 0 and Q_b x = x.
* The same inequality applies to state differences and hence bounds the inverse on consistent vector data. These are full complement vectors, not finite scalar samples or a physical readout protocol.

The kernel invokes stock R251 geometry rather than a new model of the primitive tree. The arithmetic resonance also has stock native support: r250_quarter_iff_parameters and r251_cross_finite_iff_exceptional classify the exceptional parameters and finite global periods, respectively. That latter statement is about the period of the global two-reflection product; it is not, by itself, a classification of all words in larger alphabets.

## Exact reconstruction modulo the common blind sector (Lean)

For a crossed R249 pair, use M = P_a P_b P_a, and let λ be its middle eigenvalue. From y = Q_a x and z = Q_b x, form

    t = P_a(z − Q_b y) = (I − M)P_a x.
    reconstructed = y + t + (1 − λ)^(-1) M t.

Lean proves that the difference between x and this reconstruction is the eigenvalue-one part E1(P_a x). It is fixed by both cuts, and the reconstructed vector is orthogonal to every common fixed vector. The native coefficient is r249CN · r249CL, and its algebraic normalization comes from r249C_normalizes. No infinite series or primitive-word synthesis is used or claimed. Nested pairs give the larger complement of the smaller sector as canonical representative, and disjoint pairs use the decoder above. For a reversed crossed pair swap the two inputs; for a different carrier anchor use the existing rebase covariance.

## Sharp quotient stability (analytic, compatible Hilbert realization)

Let K = ran P_a ∩ ran P_b and S its orthogonal projection. The reduced projections P' = P_a − S and R' = P_b − S act on K⊥. On that space the R249 compression has only the eigenvalues 0 and λ, with a nonzero middle eigenvector in each crossed case. Thus ||P'R'|| = sqrt(λ). For commuting cases (nested, identical, or disjoint) P'R' = 0.

The Gram operator of x ↦ (P'x,R'x), viewed on ran P' ⊕ ran R', has identity diagonal and cross norm c = ||P'R'||. Hence ||P'x||² + ||R'x||² ≤ (1+c)||x||². Subtracting from 2||x||², and applying it to (I−S)x, yields

    E(Q_a x) + E(Q_b x) ≥ (1−c) E((I−S)x).

In a crossed pair the sharp coefficient is 1−sqrt(λ): take a unit λ-mode e in ran P' and f = R'e/sqrt(λ); e+f lies in K⊥ and is an eigenvector of P'+R' of eigenvalue 1+sqrt(λ). Since r249C_lambda_closed gives λ < 1/(p+1) ≤ 1/3, the uniform squared-norm coefficient is 1−1/sqrt(3). It is the infimum of the crossed-pair coefficients, approached as the smaller arity remains two while the partner arity and the length of a binary-valid path both grow. This sharp square-root norm result is analytic, not one of the checked Lean endpoints.

## Finite families (analytic extension of the geometric argument)

A nonempty finite family of these cuts either has a disjoint pair or has a common sector. In the latter case the pairwise overlaps force the roots to be comparable by ancestry. Choose a deepest root; each other cut reaches it along its own valid word, by its overlap with the cut at that root. At this deepest root use the smallest arity of the entire family. This sector is contained in every cut. Thus an injective finite family already contains an injective pair, and the sum of all complement energies still bounds the state energy with coefficient at least one. An infinite family with no deepest root, or reads that provide only finitely many test outcomes instead of the vectors, is a different problem. This extension has not been kernel-checked.

## Verification and interpretation

21 public declarations checked in Lean 4.35.0, with only propext and Quot.sound or no axioms, against the 3.0177 source versions of the recursive import closure. The cache's 872 project-module sources were compared byte-for-byte with the SHA-verified 3.0177 archive. The 3.0180 report was the research input; its full project was not available here. No full build or 3.0180 integration is claimed.

The abstract near-parallel counterexample of 3.0180 does not occur for pairs of the present sector cuts, even after excluding their common blind components. Its mechanism may still be relevant for compressed or otherwise resource-limited families of observations, provided these are derived from actual allowed operations. No theorem here derives a physical event-selection rule.
