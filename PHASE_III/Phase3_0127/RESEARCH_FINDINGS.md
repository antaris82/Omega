# Phase 3.0127 — transport, uniform synthesis obstruction and integration

## Evidence and scope

The frozen productive registry is not promoted by a static configuration edit. The latest supplied host baseline (3.0126, identical to 3.0125) contains 2071 modules and matches every current configured module hash. The integration worktree generator adds the 11 detached modules of phases 3.0125 and 3.0126 (68 named targets), using Dot's proof-corrected sources. Claude's independent host logs refer to his distinct proof scripts, not to the same file hashes. The exact proof-corrected Dot files and all Dot logs are retained in the delivery. The generator renames the local quaternion unit type to `LiftedUnit` and removes the redundant unit hypothesis using the host-tested idempotent argument. These edits require a new kernel check. The new 3.0127 module remains detached (4 named targets). No current local Lean executable is available.

## A. Intrinsic transport of the range

On the named completion, let W(a,d)=P_d-P_a. The known covariance is T_t W(a,d)=W(tau_-t a,tau_-t d) T_t. Surjectivity of T_t gives equality, not merely inclusion, of the transported images. This is stated without an order assumption in `p3ee_increment_range_transport`; nesting is needed for the orthogonal projection interpretation, not the range identity. For the spine, define C_z = W((z+1,b),(z,b)). Primitive translation is z -> z+t, and the transport uses the opposite sign in its anchor covariance. Hence T_-1 C_z=C_(z+1) T_-1. `p3ee_spine_cell_onto` states surjectivity on this image without choosing a vector representative. Orthogonality of adjacent cells follows from the actual `p3ed_two_spine_cells_orthogonal`; the general ordered-interval lemma is `p3dg_increment_orthogonal`. The remaining spine obligations are arbitrary separated cells and two-sided exhaustion on a precisely specified carrier. The selected four-track bank of Dot's construction is not identified with the spine cells.

## B. A robust finite word-length obstruction (analytical proof)

Assume the compatible classical real Hilbert realization used in 3.0117 and Dot's selected bank. Let E be a 4k-dimensional invariant quaternionic block sum and J an orthogonal complex generator on E (J^2=-I). Let W be any actual finite Response word acting orthogonally on the full carrier. No assumption that W preserves E is needed.

If rank(W-W*) < dim E, the restriction of W-W* to E has a nonzero kernel vector. Choose a real unit vector x in this kernel. Since Wx=W*x,

    <Wx,Jx> = <x,WJx>.

Writing alpha for this common real scalar gives

    ||Wx-Jx||^2 = 2-2 alpha,
    ||WJx-J(Jx)||^2 = ||WJx+x||^2 = 2+2 alpha.

Their sum is 4. Thus at least one error is at least sqrt(2). Contrapositively, uniform error strictly below sqrt(2) on E forces rank(W-W*) >= 4k. With the actual pairwise rank bound used in 3.0117 and Dot's report, rank(W-W*) <= L(L-1) for a word of L elementary reflections. The necessary word budget L(L-1)>=4k therefore holds not just for exact quaternionic squares but for every uniform approximation to a generator with error <sqrt(2). The bound is strict in the tolerance; identity attains error sqrt(2) on E with zero skew rank. This is not a sufficient synthesis budget.

A parallel argument for a commutator K=UVU^-1 V^-1 and target central sign -I on E gives rank(K-I)>=4k if ||(K+I)|E||<2: a nonzero x in E intersect ker(K-I) would have error 2. Under the existing pairwise rank estimate, 2mn>=4k for lengths m,n. This is a stable obstruction even when the primitive word approximants do not preserve the selected blocks exactly.

## C. Sharp global operator-norm and essential-norm distances

Let J be the blockwise quaternionic generator on the infinite selected bank and identity off the bank. For every finite word W, W-W* has finite rank. For every norm limit of words its skew difference is compact. On an orthonormal sequence x_n in the bank, (W-W*)x_n tends to zero in norm. The identity used above becomes an asymptotic equality: the sum of the two squared errors tends to 4, since both x_n and Jx_n are weakly null. Therefore the distance from J to every word in the norm closure is at least sqrt(2), even after subtracting an arbitrary compact operator from J-W. The identity word attains sqrt(2) because J is skew on the bank and identity off it. Hence the infimum of both norm and essential-norm distances to the word norm closure is exactly sqrt(2). The corresponding central sign has distance exactly 2 from the norm closure of finite-word commutators (as in Dot's result). These are metric obstructions, not claims about the existence of a canonical dynamics. The proof uses real pairings only; complexification is unnecessary.

## D. Consequences for the continuum and information thread

Strong approximation of a blockwise generator can coexist with a fixed positive uniform error. A state-dependent exact tail certificate and a finite observable sector do not imply a uniform operator-norm approximation. Conversely the stable rank estimate gives a quantitative resource lower bound for improving accuracy on a growing number of faithful four-dimensional blocks. No new physical time, region-selection law, or autonomous interaction is assumed. The return-series zeta factor in Dot's odd-cycle calculation counts multiples of the finite period only; it is not the energy spectral zeta. A connection would require a common generator or invariant domain and control of the corresponding spectral tails. The two-sided energy error formula should be used to attack constructive exhaustion on the actual spine, before identifying it with the chosen bank.

## Dependencies and next host tasks

- `Phase3_0124.RecordMonotonicity`: actual spine order; `Phase3_0119.SelectionTransport`: right inverse and covariance; `Phase3_0126.WanderingIncrement`: transported difference; `Phase3_0126.SpinChartTransport` and `WanderingWindowBound`: orthogonality and energy error.
- `Phase3_0117.WordBudget`, R252/G564 and Dot's research report: finite-rank estimates, conditional classical completion. The new robust rank results above are mathematical proofs conditional on those estimates, not Lean theorems.
- `Phase3_0126.SpinWanderBridge` already contains the full eight-lift action; Claude's ConjugationTable is independent evidence, not a second production implementation.
- Build the pending integration worktree, export actual scoped T/V and binders, and validate the detached TransportedIncrement module. Only then merge graph, registry and knowledge projection. The comparison snapshot must be rebuilt and rebaselined separately after retiring duplicate files.
