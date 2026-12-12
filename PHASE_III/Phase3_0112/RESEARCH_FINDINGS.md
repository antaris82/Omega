# Phase 3.0112 — Residual cells and all-prefix reversible coupling

## Evidence and scope

The input full project is Phase 3.0111 (SHA-256 08cd6d8b2d7d44a50b626721b8eda0dea8ae0aed4e680966f1a945ea15574452).
Claude's supplied 3.0111 host baseline matches all 2019 configured source hashes. The supplied host status and baseline are byte-identical to their retained recon members. All 31 isolated public profiles match the per-module logs. The 3.0110 integration is host-confirmed. The seven 3.0111 modules are configured unchanged for the next integration; no local kernel execution is claimed.
Dot's original detached review and 20 profiles are retained in HOST_EVIDENCE; only its two import paths are adapted in ResidualCells.lean, so the adapted source is not promoted to kernel-checked status.

The input inventory covers all 2106 Lean files. REUSE_INVENTORY.tsv is a lexical scan of every input source, not a semantic certification of every declaration. Targeted actual declarations are in RESEARCH_MAP.json.

## Reuse and closure obligations

- G441 `omegaHaarCylinder_split` already supplies the exact word split required by the aligned-anchor witness. No new list arithmetic is needed. G491 `omegaEqualDepthPrefix_suffix_unique` is available for a uniqueness proof; that proof is not added here.
- Dot's rational normalization, actual residual rank expressions, regional membership, aligned paths, and cone separation are adapted in `ResidualCells`.
- `ResidualProjectors` uses the actual evaluation law and fixed-vector witness to propose idempotence and self-adjointness, then reuses G659 `r177Reflection_involution` and `r177Reflection_selfAdjoint` for isometry. It does not duplicate rotation algebra.
- `ExteriorConnectivity` extends `p3di_supernode_equalise` by reachability along finite positive edges in either orientation, reusing the existing free-minimum theorem. It does not assert that every actual infinite side branch has a finite-energy admissible constant extension.
- `GeneratedWord` constructs the exact 16-factor response expression using the existing generic projector reflection and proposes its pairing conservation; no new rotation algebra is introduced.
- G716/G717 and `HistoryPersistence` concern primitive sector histories. `AngleIterationReadout` is a primitive-sector angle-mode theorem; it cannot be instantiated with arbitrary generated rank projections by changing the symbol names. G598/G659 furnish the generic projector-reflection interface.

## New analytic result: a 16-factor word in three existing generated rank reflections

Take Dot's orthonormal disjoint residual lines a,b and common normalized mediator m, all on the same rebased response energy carrier. Their Gram entries are <a,b>=0, <a,m>=<b,m>=h=p^(-s), with s>=2 and h<=1/4. The Gram matrix G in the ordered (a,b,m) basis is [[1,0,h],[0,1,h],[h,h,1]]. Its eigenvalues are 1 and 1+-sqrt(2)h, so it is positive definite. The unit-vector notation uses the analytic real energy model; rational coefficients can instead be evaluated on the equal positive norm squared unnormalized residuals. Existence of the named modes is as in Dot's geometric construction, not a generic postulate of three arbitrary directions in Omega.

Write A,B,M for the actual normalized rank projections and S_X=I-2X. Let

    K_A=(S_M S_A)^2, K_B=(S_M S_B)^2,
    C=K_A K_B K_A^(-1) K_B^(-1).

The written product is evaluated rightmost first. Its 16 factors are M A M A M B M B A M A M B M B M, each letter standing for S of the corresponding projector. The inverse blocks reverse their four letters. The use of 2X-I instead changes only a global sign at odd prefixes and leaves all stated weights unchanged. There are no state resets, no new compressed projector and no inverse-overlap amplification in this word. However these are generated residual projectors, not original primitive sector projections.

In the oblique basis, the three matrices are I-2 e_i G[i,:]. Their product has leading coefficients

    C = I + 16 h^2 [[0,-1,0],[1,0,0],[0,0,0]] + O(h^3).

The symbol O here is made quantitative as follows. On E=span(a,b) let U be rotation with Cayley parameter t=8h^2, so d=(1-t^2)/(1+t^2), e=2t/(1+t^2). On the orthogonal complement U is identity. Since m=h(a+b)+m_perp, the oblique matrix is

    U=[[d,-e,h(d-e-1)],[e,d,h(d+e-1)],[0,0,1]].

The polynomial numerator D=(1+64h^4)(C-U) has zero coefficients through degree two entrywise. For each polynomial sum_i d_i h^i in D, bound its absolute value by h^3 sum_{i>=3}|d_i|4^(-(i-3)). The resulting nine exact rational bounds in row-major order are

    21289/512, 21329/512, 19693/256,
    2067/32, 1611/32, 1599/16,
    135725/1024, 99829/1024, 24705/512.

Their squared sum is less than 240^2. The denominator is >=1. Thus the Euclidean coordinate operator error is <=240h^3. The energy-norm conversion factor is sqrt((1+sqrt(2)h)/(1-sqrt(2)h))<3/2 (use sqrt(2)<3/2). Both maps fix the orthogonal complement of the three-vector span at complete cycles, so the full energy operator error satisfies

    ||C-U|| <= 360 h^3.

`EXACT_CHECK.py` reconstructs the polynomial product and verifies all coefficient identities and rational inequalities, as well as finite prefix checks. The universal norm inequality is the analytic argument above, not inferred from the samples.

## All-prefix bound and nontrivial transfer

Both C and U are isometries, hence ||C^n-U^n|| <= 360 n h^3 by telescoping. For any prefix F_j of the written word in execution order, only the M letters can leave E. The one-factor off-diagonal block norm is 2||E m|| ||(I-E)m||=2 sqrt(2) h sqrt(1-2h^2)<=3h. The other two letters preserve E exactly. There are at most eight M letters in a prefix. Repeatedly split a vector into its E and (I-E) components; the block on the complement has norm <=1. Therefore ||(I-E) F_j E|| <= 24h. For any unit x in E,

    ||(I-E) F_j C^n x|| <= min(1,24h+360nh^3).

This includes every prefix, not merely complete cycles.

The comparison angle is theta=2 arctan(8h^2). Choose n nearest to pi/(2 theta). Since 8h^2<=1/2 and arctan(t)>=t/(1+t^2), theta >= (64/5)h^2; pi<4 and h^2<=1/16 imply n<=1/(4h^2). Thus

    |<b,C^n a>| >= max(0, 1/sqrt(1+64h^4) - 90h).

This tends to one as h tends to zero. At every complete cycle and every intermediate prefix up to the transfer horizon the exterior weight is <=min(1,(114h)^2). This is an existence result for a chosen reversible generated word. It is not exact confinement at each letter (unlike Dot's two newly generated factors), not a physical lifetime, and not a primitive-sector synthesis. The constants are deliberately conservative and no optimality claim is made.

The suppression parameter is common-mediator depth, not generally the distance between the local roots. Dot's sibling family can keep the root distance fixed at two; his alternative split placement allows increasing root distance.

## Counterchecks and interpretation boundaries

1. Unrestricted response expressions can amplify h^2 by h^(-2), allowing the exact supported swap. This falsifies a universal algebraic distance-barrier claim.
2. Dot's primitive binary/ternary reflection has two-line leakage 7/16 independent of s. Its local partner retains that part within the same spatial cell. Neither result proves that every primitive word fails.
3. For the earlier two-reflection example with c=p^(-s), the exact integer-step leakage is sin^2(2n arcsin c). Claude's phrasing of an exact return near a real-valued cycle count is generally false: if p^s>=3 then the trace of the plane rotation (up to sign, 2-4c^2) is rational and nonintegral. A finite-order plane rotation has an algebraic-integer trace; a rational algebraic integer is integral. Return to the line at a positive integer step would imply finite order after at most doubling that step. Therefore no exact line return occurs in this regime. For p^s=2 the trace is integral and finite order is possible (indeed a line return after three steps). The first continuous threshold divided by the angle is a sufficient discrete prefix bound after flooring, not an unconditional exact integer first-exit formula.
4. An exactly reducing subspace for a reversible chosen alphabet cannot attract energy from its reducing complement: its projection weight is conserved. Stable identifiable cells when already occupied do not prove spontaneous formation. The universal no-go concerns self-adjoint readout endomorphisms on the named carrier invariant under every sector projector, not arbitrary absent representations.
5. The static all-arity Hankel truncation still does not imply a dynamical operator bound. The coherent carrier map remains open.

## Next discriminating research tests

- Primitive alphabet: identify actual sector projectors whose compression to the three-mode carrier equals, or approximates uniformly in every intermediate prefix, the rank reflections. Prove the required cross-block norm control or a quantitative obstruction. Do not equate algebraic membership with word synthesis.
- Distinguish record-line, four-dimensional cell, and full cone support in every bound. Track the cost in original sector letters, if a synthesis exists.
- Determine whether a canonical selection principle can be derived from Omega response, rather than selecting a weak word because it has the desired outcome. Test symmetry, locality, composition, and the strongest counterexamples.
- Continue the operator-valued exterior and Hamiltonian carrier-map branches; do not identify spatial moment measures with temporal memory without proof.

## Lean status

38 declarations in five detached candidate modules: 20 adapted original Dot declarations, 18 new declarations (including the explicit generated word and its isometry candidates). The original Dot source was host-checked separately, but the import adaptation and all new proofs require a kernel run. The complete commutator estimate is analytical and is not included as a Lean theorem. No new axioms or mathematical source changes to the previous project are intended. The local environment has no lean/lake executable.
