# Ω complement network: global interaction geometry

**Baseline:** CNNA Phase 3.0161, `CNNA_Phase_3.0161_StoredPhase_FullProject.zip`.  
**Status:** isolated research handoff; analytical derivations and executable exact-rational checks; Lean candidates are **not kernel checked** in this environment. No baseline file has been edited, no new production dependency has been registered. The numerical references below are actual arities (2, 3, …); the native Lean stage index `b` has arity `r248Arity b = b+2`. All words in Python are in forward path order, unlike the reversed word-list representation in several Lean definitions. A local chart root is an arbitrary reference node, not a root of Ω.

## 1. Baseline dependencies and scope

- `PHASE_III/Phase3_0148/ResponseComplementNet.lean`: `p3netDelta`, `p3net_delta_chain`, `p3net_sibling_product`, orthogonal node partition.
- `PHASE_III/Phase3_0148/GenesisEdgePreparation.lean`: `p3gpEdge`, fixed-space, idempotence, self-adjointness, stage dependence.
- `PHASE_II/RESEARCH_R248_GENERAL_ARITY/R248C_FormTailLift.lean`: `r248C_stage_pure`, `r248C_stage_exit`, `r248C_DK`, `r248C_project_ancestor`, `r248C_profile_energy`.
- `PHASE_II/RESEARCH_R249_GENERAL_BLOCKS/R249_BlockPairing.lean`: normalized evaluation representers and orthogonal blocks; `R249_AncestorMatrix.lean`: `r249_Q_ancestor`, `r249_block_below_fixed`, `r249_block_disjoint_zero`; `R249_AncestorInvariance.lean`: `r249Eta`, `r249_eta_pair_anc`, `r249_profile_projection`; `R249_BlockDensity.lean`: block totality; `R249C_PathProjectors.lean`: the rank-one middle projection and closed eigenvalue.
- `PHASE_II/RESEARCH_R251_GEOMETRIC_CLASSIFICATION/R251_SectorGeometry.lean` and `R251_SectorPeriods.lean`: exhaustive sector cases and commutator vanishing outside crossing cases.
- `PHASE_II/RESEARCH_R252_GENERAL_COMPLEX_SUPPORT/R252_RankOneSupport.lean`, `R252_PathSupport.lean`, `R252_RebaseSupport.lean`: two-dimensional commutator support, explicit image, rebase covariance.
- `PHASE_III/Phase3_0100/GlobalCommutant.lean`: `p3cx_global_real_commutant_scalar` for additive, scalar-linear endomorphisms commuting with all sectors.
- `PHASE_III/Phase3_0004/ProfileScale.lean`: `p3d_eta_projection_gen` as a further possible native bridge.

Let P_p(u) be the actual orthogonal response projection on the global energy completion, and D_p(u,v)=P_p(u)-P_p(v) for a nonempty p-selected path. These are not projections on a spatially drawn graph. The investigation distinguishes ordinary overlap, noncommutative coupling, and a distance on operators. No spacetime metric, probability, physical dimension or preferred embedding is asserted.

## 2. Finite overlap geometry and a no-go result

For an absolute chart depth H retain the complete harmonic Haar blocks whose origins have depth < H, in the p-selected cone at u excluding the selected cone at v. The resulting finite-rank orthogonal projector D^(H) retains infinite harmonic tails of each included block; it is **not** the finite Dirichlet projector obtained by cutting edges at H. It is an increasing block approximation to D. Block dimension is p−1 and rank is (p−1) times the block count.

The normalized Hilbert–Schmidt Gram is K_ij=Tr(D_i^(H) D_j^(H))/sqrt(rank D_i^(H) rank D_j^(H)). Its squared distance is 2−2K_ij. For distinct fixed arities p,q and fixed nonempty path complements, ranks grow as positive constants times p^H,q^H. Since 0≤Tr(DE)≤min(rank D,rank E), K_pq→0. This limit is an obstruction for this particular normalization and common absolute horizon, not a theorem that mixed interactions vanish. A relative horizon also has the same exponential growth-rate issue. No canonical trace on the infinite projection family has been assumed.

Exact block overlap formula: for p≤q and common block origin, Tr(P_block,p P_block,q)=(p−1)^2 q/[p(q−1)]. For a p-block at an ancestor of a q-block with selected path length k≥1, the trace is (p−1)^2(q−p)/[p(q−1)p^(2k)]. Otherwise the trace is zero (including the reverse ancestor arrangement for p<q); at equal arity distinct blocks are orthogonal. Derive these identities by inserting the full gradient pairing into the local Gram inverse p/(p−1)(I−J/p). The cross pairing is a geometric series with common-tail ratio min(p,q)/(pq). `EXACT_GEOMETRY.py` evaluates the trace by exact rational counting and independently checks explicit gradient sums and small full Gram matrix products. The finite family is 38 operators, actual arities 2..5, roots o,0,1, and proper path lengths 1..3. The sample is not an exhaustion of Ω.

## 3. Exact noncommutative coupling for full complements

Define K(A,B)=[A,B]=AB−BA. For two path complements on the same path u→v and p≤q, nesting gives D_pD_q=P_p(u)−P_p(u)P_q(v) and D_qD_p=P_p(u)−P_q(v)P_p(u). Consequently [D_q,D_p]=[P_p(u),P_q(v)]. The special middle eigenvalue is

    lambda = (q−p)/((p+1)(q−1)) * (1−p^(−2k)).

R252's rank-two plane gives ||K||_op^2=lambda(1−lambda) and ||K||_HS^2=2lambda(1−lambda). For p=2,q=3,k=1 the latter is 7/32. This is a finite-rank invariant of infinite sector projections, not a normalized trace of the projections themselves.

### 3.1 Analytic radial-cone reconstruction of the crossed commutator

For a selected proper path u→v in arity p<q, define η=the R249 ancestor evaluation representer (rebased to a common pin), ξ=the R248/R249 profile at v with arities p,q. R249's block trichotomy and `r249_Q_ancestor` imply, on the dense p-block family, P_q(v)P_p(u)=P_p(v)+|ξ><η|. On below blocks both sides are the identity; on disjoint blocks both vanish; on strict ancestor blocks the coefficient is the selected amplitude times p to the negative suffix length. The η pairing gives precisely this coefficient. Extend by boundedness/density and take the adjoint:

    [P_p(u),P_q(v)] = |η><ξ| − |ξ><η|.

The proof is analytical here; the native Lean theorem with this exact unnormalized η/ξ representation and the rebase/pair bridge still needs host formalization. It is compatible with R252's already stated normalized support formula. In particular ||η||²=L_k=sum_{j=0}^{k−1}p^(−2j), ||ξ||²=e=(p−1)(q−p)/(p²(q−1)), <η,ξ>=L_k e=lambda.

For exact mixed-arity Gram calculation, use primitive oriented-edge gradients. Let R_p(w) denote the bookkeeping gradient which is p^(−n) on a selected edge whose endpoint lies n≥1 steps below w, and zero otherwise. Let E(wc) be the unit gradient of the edge w→wc. These auxiliary radial and edge atoms are used inside the ambient square-summable gradient pairing; we do **not** assert each individual radial atom is a response vector of the native completion. The balanced p-block with amplitude a_c has gradient

    (p−1)/p * sum_c a_c (E(wc)+R_p(wc)).

This follows from the actual shifted-Haar potential and frozen extension outside its selected cone. From R248C's pure/exit potential formula, D=(p−1)/(p(q−1)), D(1+kappa)=1/p, the potential inside the q-selected cone is

    (1/p)(1−p^(−scan_p(w))) + D q^(−|w|).

Its gradient (subtract parent potential) is exactly

    ξ(p,q,v) = (p−1)/p * (R_p(v)−R_q(v)).

Constants and pin choice disappear from gradients. For radial atoms, if v is k steps below u on a p-selected path (k may be zero),

    <R_p(u),R_q(v)> = p^(−k)/(max(p,q)−1).

In the reverse ancestor case exchange arguments; otherwise the pairing is zero. Edge/radial pairings are simply the appropriate p^(−n) or zero; edge/edge pairing is Kronecker. These formulas follow by summing the common selected tail, and are evaluated in Fraction arithmetic without an infinite loop or a depth truncation. For the wedge K(U,V)=|U><V|−|V><U|, the finite-rank trace identity is

    <K(U,V),K(X,Y)>_HS = 2(<U,X><V,Y>−<U,Y><V,X>).

This is the scalar algorithm of `FULL_INTERACTION.py`. It computes the signed vector commutators, not just individual pair norms; signs and cancellation are retained. The native bridge should formally identify the common-edge gradient inner products with `omegaHaarCompletion_pair` (see `omegaHaarCompletion_pair_converges` and `r228_blockLift`), including arbitrary anchors, word order, rebase, and frozen exterior. Exact arithmetic validates scalar consequences, not the formal bridge itself.

### 3.2 Universal rank bound for pairs of path complements

The four-term expansion of [D_p(u,v),D_q(s,t)] is the signed sum of four sector commutators. For p=q all terms vanish. For p<q all nonzero terms have the smaller-arity anchor as the proper ancestor of the larger one. Set η(a,w)=0 unless that crossing condition holds. The profile ξ(p,q,w) depends on the larger-arity anchor root and the arities, **not** on the smaller-arity ancestor origin. Thus the four-term expansion regroups exactly into two wedges:

    K(η(u,s)−η(v,s), ξ(p,q,s))
      − K(η(u,t)−η(v,t), ξ(p,q,t)).

The full commutator therefore has rank at most 4, not merely 8. This upper bound is attained in the experiment. `CHECK_RANK.py` uses rational Gaussian elimination of GJG, where G is the Gram of the at-most-four spanning vectors and J is the signed skew coefficient matrix. Rank(GJG) equals rank of the represented operator, since the finite span and its adjoint coordinate map are faithful on the span. No numerical rank threshold is used for these counts.

## 4. Geometry of interaction signatures

A coupling norm is not a distance: many different complements commute. To derive a Hilbert geometry relative to a finite comparison bank B, use the whole signed operator signature

    F_B(D) = ([D,E])_{E in B},
    G_B(D,F) = sum_{E in B} <[D,E],[F,E]>_HS.

This is positive semidefinite by construction. The induced distance is the Hilbert norm of the signature difference, generally a pseudometric for a finite bank. In the 38-operator sample (bank equals sample) exact rational elimination gives Gram rank 30 and centered affine embedding rank 30. The sample has one zero-distance pair: D_2(1,10) and D_2(1,11). The extra reference D_3(1,100) separates them with squared signature-distance contribution 7/32. This counterexample rules out interpreting a single finite bank as intrinsically complete. The two-dimensional picture is a lossy classical MDS embedding; its normalized distance stress is about 0.51848. It is not a faithful 2D embedding or evidence of 30 physical dimensions.

### 4.1 Removing the finite bank dependence: proposed global metric

At each actual arity p≥2, take two distinct child sectors. With D_i=P−P_i, D_j=P−P_j and P_iP_j=0, one obtains

    P = D_i + D_j − D_i D_j.

Hence any additive scalar-linear operator commuting with *all elementary complements* commutes with every sector projector. By the baseline global real commutant theorem it must be a scalar multiple of identity. This is a strong analytical reduction; `ComplementInteraction.lean` contains native candidates for the reconstruction and commutant transfer. It is not a claim that the new candidates passed a host build.

For nonzero proper orthogonal path complements, if D−F=cI, evaluate on a nonzero vector in the range and in the kernel of D. The idempotence of F requires both 1−c and −c to be in {0,1}, so c=0. The nontrivial range and kernel follow from the strict path (root detail versus child-sector mode). Therefore the all-complement commutator family separates distinct path complement **operators**. Distinct labels that give the same operator are not distinguished or presumed distinct.

A bank-independent metric candidate on those operators is

    d_infty(D,F) = sup_{E proper path complement} ||[D−F,E]||_HS.

Each commutator of two path complements has rank≤4, and the operator norm of the commutator of two orthogonal projections is ≤1/2 (off-diagonal block norm squared is bounded by A−A²≤I/4). Therefore each HS norm is ≤1, and d_infty≤2. Positivity, symmetry and triangle inequality follow from the norm and supremum; separation follows from the commutant reduction and the proper-projection argument. This is an analytical metric proposal on the real Hilbert representation, not a kernel-checked native metric. It is independent of state, finite reference choice and tail horizon. The choice of HS norm plus supremum is still a modeling choice, not a unique or derived physical distance. No actual all-complement supremum is evaluated. `GLOBAL_METRIC_LOWER.py` computes exact lower bounds over a finite bank; the elementary subclass suffices for separation and the same rank bound holds. An elementary-only supremum also defines a metric, but the numerical lower bounds use all proper path complements in the finite bank. No equality of these two metrics is asserted.

## 5. Executed tests and results

- `EXACT_GEOMETRY.py`: 294 primitive finite-edge gradient comparisons, 54 block-trace matrix comparisons, 16 complete finite-projector trace comparisons, 624 reconstructed R249 eigenvalues, 2,223 finite trace bounds. Horizons 3/4/5: mean mixed normalized overlaps 0.250808/0.202203/0.166565; at H=5 centered finite-geometry numerical rank 34, 2D variance fraction 0.33462, stress 0.48711.
- `FULL_INTERACTION.py`: 392 exact checks of the crossed norm/overlap/commutator formulas, 7,802 exact profile-gradient comparisons against the R248C potential, 703 unordered complement pairs with exact Gram and HS squared couplings. 318 nonzero, including 136 with more than one cross term before grouping. Example rank-four pair D_2(o,0),D_3(1,10) has HS squared 191/512. Largest sampled HS squared 1047/2048, smallest positive 49143/134217728. Exact signature Gram rank and centered rank 30.
- `CHECK_RANK.py`: of the 703 pairs, 385 have rank 0, 230 rank 2, 88 rank 4. No rank above 4. An additional reference resolves the single degeneracy.
- `GLOBAL_METRIC_LOWER.py`: exact finite max lower bounds on the all-path supremum. 39 references separate all 703 target pairs; smallest positive squared lower bound 183/2048, largest 2607/2048. Adding the extra reference strictly improves 24 pair bounds. These are not global distances.
- Independent finite graph elimination: load the baseline `R228_IndependentDirichlet.py`, solve harmonic values exactly, construct the finite projection matrices via floating-point QR, compare HS squared commutators for six cases at H=3,4,5. Four nonzero cases approach the analytically reconstructed full values; two zero cases remain at floating-point zero (~10^-28 or less). Example same-edge 2→3: 0.1593600, 0.1878525, 0.2027737 versus full exact 7/32=0.21875. Mixed-depth example 2:o→0,3:o→00 gives full 31/512, versus 135/512 for 2:o→1,3:o→00. This checks cancellation rather than just single-plane norms. Finite convergence is supporting evidence, not the derivation of the infinite limit.

## 6. Host verification loop (fail closed)

`ComplementInteraction.lean` is an isolated source candidate, no mathlib imports, no `sorry`, `admit`, `native_decide` or `classical` in the candidate. It uses two native polynomial certificates (`decide +kernel`); their execution is pending. The 10 public theorem candidates concern forward and reverse products, crossed reduction and image, same-path reduction, four-term expansion, rank formula, sibling reconstruction, and transfer to the global commutant. The exact wedge/primitive-gradient bridge, universal rank≤4 in native Lean, and global supremum metric are **analytical targets**, not formalized theorems in this candidate.

1. Verify baseline archive and source hashes. Build baseline target modules (`lake build Phase3_0148.ResponseComplementNet Phase3_0100.GlobalCommutant RESEARCH_R252_GENERAL_COMPLEX_SUPPORT.R252_RebaseSupport`). In a disposable checkout, place `ComplementInteraction.lean` at the project root and run `lake env lean ComplementInteraction.lean`, capturing exit code and `#print axioms`. Do not modify the production manifest until reviewed. If a Lean elaboration or proof failure occurs, retain the log and correct the candidate; do not promote partial success.
2. Independently review four-term sign orientation, the native path reversal convention, rebase of η/ξ, the actual edge-gradient norm bridge, and the grouping by larger-arity anchor. Formalize the unnormalized wedge identity first; then rank≤4 and HS Gram identity, with scalar finite certificates separate from the operator representation theorem.
3. Re-run the numerical scripts, compare JSON/CSV outputs and exact fractions. Verify with a second implementation for selected rank-four and cancellation cases. The finite Dirichlet check uses the existing baseline solver, independently of the radial-cone Gram algorithm.
4. Review the commutant reduction, proper-projection range/kernel witnesses, and global metric boundedness/separation. If accepted, consider a native constructive realization via finite sup bounds and convergence before adding any classical supremum object.
5. Do not equate any finite MDS rank, coupling graph layout, or metric with physical spatial dimensions. No claim is made about spacetime reconstruction or detector event selection. Investigate connections to the current Genesis stored-phase work only after the bridge passes.

## 7. Reproduction

Run in the review folder with Python 3 and numpy, matplotlib. `EXACT_GEOMETRY.py` and `FULL_INTERACTION.py` use `fractions.Fraction`; `FULL_INTERACTION.py` uses exact rational Gaussian elimination for rank. `CHECK_RANK.py` and `GLOBAL_METRIC_LOWER.py` load only the mathematical definitions of `FULL_INTERACTION.py`. The optional baseline argument enables the six independent Dirichlet checks (requires sympy only because the baseline solver imports it). Use the original or the combined project archive as argument:

    OPENBLAS_NUM_THREADS=1 python EXACT_GEOMETRY.py
    OPENBLAS_NUM_THREADS=1 python FULL_INTERACTION.py /path/to/baseline-or-combined.zip
    OPENBLAS_NUM_THREADS=1 python CHECK_RANK.py
    OPENBLAS_NUM_THREADS=1 python GLOBAL_METRIC_LOWER.py

All four scripts completed successfully here. A first version of the full interaction driver timed out while using SymPy's generic rank routine; it was replaced with direct rational elimination and successfully rerun. No Lean executable or Lake was found in the execution environment. No formal build was performed. The analytical and numerical results should remain isolated until the host review succeeds.
