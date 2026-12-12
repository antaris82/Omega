# Phase 3.0164 — Global flag coupling and algebraic bridge tests

## Evidence and scope

Claude's patched 3.0163 is the baseline. Five Phase3_0162 modules (36 named targets) are productively integrated; eight Phase3_0163 modules (55 named targets) passed detached. The three-line TreeN patch and its metadata are adopted exactly. The scoped integration premise export actually contains 65 theorem records (36 indexed endpoints); its graph has 48 N, 769 T, 1848 V. No local Lean executable is available. Dot supplies 19 + 7 isolated audit profiles for his original two modules. The first is unchanged; the second has its import qualified. The new general profile wedge and two Bargmann statements are unelaborated native candidates. No separate mathematical number carrier is introduced.

All infinite analytic statements use the same compatible real Hilbert realization as the earlier full-gradient review: the named Response embeds isometrically into the closed gradient subspace H of the square-summable oriented edge carrier G. The R248/R249 radial identities are used in that realization, not claimed kernel-verified on the gradient side. The chosen coupling joins the actual orthogonal arity flags at adjacent oriented anchors. It is not a uniquely derived physical law, spacetime, time generator, or mass construction. Dot's original findings and validation logs are preserved separately under ANALYTIC_EVIDENCE.

## 1. The all-grade form is bounded

This improves Dot's closed-form result: its maximal square-summable commutator domain is all H. Write A_(u,2)=P_2(u), A_(u,p)=P_p(u)-P_(p-1)(u) (p>2). Define T_h x=([A_(u,i),A_(v,j)]x) over edges u->v with parent grade h and all flag cells. Extend the sector projections to G by zero on H-perp. The two orthogonal flag families at grades h and h+1 give ||T_h||^2<=4, also on G. They have gradient support strictly below the parent grade h. For each integer k let x_k be the ambient edge endpoint grade-k component of x. No claim is made that x_k lies in H.

For k=h+r, r>=4, use the stage-against-cell differences of GenesisCrossCutCoupling. At one edge u->v=uc, the only nonzero stage commutators V_(p,j)=[P_p(u),A_(v,j)] have c<p and j>p. By the one-edge dyad bridge and the radial profile, V_(p,j)=eta wedge theta_(p,j), eta=eta_(p,u,c) unit, theta=A_(v,j)eta; sum_j ||theta||^2<=1. Here wedge(a,b)x=a<b,x>-b<a,x>. The actual radial expressions are theta=(p-1)/p*(R_(j-1)(v)-R_j(v)) for j>p (also j=p+1). The edge shell at distance L=r-1 from v of R_s has squared norm s^(-L).

There are two estimates on one input shell:

* For fixed p,u, the eta_(p,u,c) shell vectors, summed over all p children, have Gram p^(-(r-1))*(delta_cd-1/p). Indeed their first-edge coefficients are delta_cd-1/p; each additional shell replicates each coefficient p times and divides its amplitude by p. The matrix delta-1/p is the orthogonal projection onto balanced coefficients. Across different u at grade h, their supports are disjoint. Thus sum_(u,c) |<eta,x_k>|^2 <= p^(-L)||x_k||^2.
* For fixed p,j, the theta shell vectors have disjoint support over all child anchors v reached from grade h. Their squared norms are <=2*((j-1)^(-L)+j^(-L)) because (p-1)/p<=1. Consequently sum_(u,c,j>p) |<theta,x_k>|^2 <= 4 sum_(s>=p) s^(-L)||x_k||^2. The sum over p of this estimate is <=4 sum_(s>=2)(s-1)s^(-L)||x_k||^2.

Using ||a-b||^2<=2(||a||^2+||b||^2) on each wedge and the factor-4 stage-to-flag row estimate, we obtain

    ||T_h x_k||^2 <= 8 [sum_(p>=2) p^(-L) + 4 sum_(s>=2)(s-1)s^(-L)] ||x_k||^2
                   <= 40 * 2^(-(r-4)) ||x_k||^2.

For the last bound factor out 2^(-(L-3)); both sums at L=3 are at most sum_(p>=2) 1/[p(p-1)]=1. For r=1,2,3 use the cut bound 4, and for r<=0 the contribution is zero. These estimates are uniform in finite arity and anchor rectangles, then extend by monotone exhaustion in the stated classical realization. All shell estimates concern the ambient gradient extension of the *same* commutators, not an independent gradient dynamics.

Choose a_r=2 for r=1,2,3; a_r=(13/2)*(3/4)^(r-4) for r>=4; a_r=0 otherwise. Its sum is 32. For finite shell sums, ||T_h x||<=sum_r a_r ||x_(h+r)||. Apply Cauchy-Schwarz with weights a_r and sum over h (equivalently the elementary l1-l2 convolution estimate). This proves

    Q(x) = sum_h ||T_h x||^2 <= 1024 ||x||^2.

Pass to arbitrary x by density of finite ambient edge-shell sums and coordinatewise continuity, or directly by the same uniform bound on finite sets of output coordinates. Thus the original Q is a bounded positive form on all H; T is bounded, L=T* T is bounded positive self-adjoint. The bound is deliberately coarse, not optimal. The previous density proof on the Haar span was sufficient for closedness; the new bound supplies a stronger all-domain statement. Dot's high-label upper bound 27/(a-1) and trivial-kernel proof then give a bounded injective operator with zero in its essential spectrum. Adding the bounded longitudinal defect still has no positive lower bound by Dot's packet test. The gap statements concern precisely this flag form and the specified transport addition.

## 2. Essential spectrum and noncompactness

In the same gradient realization U is the existing energy-isometric longitudinal translation and shifts all edge grades by one. Finite grade support approximation implies <x,U^n y> -> 0 as |n| -> infinity for all x,y in G and hence H. No nonzero finite-dimensional U-invariant subspace exists (a unitary on such a subspace cannot have all its matrix entries tending to zero). The all-grade form is U-invariant, so L commutes with U. Every nonzero spectral projection of L is invariant under U, hence infinite-dimensional. Every spectral point of L is therefore essential in the usual self-adjoint finite-multiplicity-isolated-point convention. This also applies to the longitudinal-defect addition. The operator is noncompact: for instance the binary one-edge witness has Q>=7/64, and its unit translates tend weakly to zero while retaining that energy. No statement about absolutely continuous versus singular or infinite-multiplicity point spectrum follows.

## 3. Native unnormalized wedge and rank bound

The existing ff_cross_adjoint and ff_cross_project_on_base (Phase3_0154.ExteriorCrossTransfer) already express PQ and QP as the common meet term plus opposite dyads with eta and the profile xi. The new candidate ff_cross_profile_wedge cancels the meet, without computing a normalization or dividing by a norm. This is a general selected-path identity, at the base pin, not merely the one-edge ff_cross_eta_dyad. The arbitrary-pin form still needs the actual rebase step; the compatible gradient formulas are separate. In a complement-commutator four-term expansion, for smaller arity p and larger q, all cross wedges at each of the two larger-arity endpoints share the profile xi_(p,q,v). Linearity in eta groups the four terms into at most two wedges; hence image dimension <=4. Nested and disjoint terms vanish. This remains an analytic global rank bound pending the native full case classification/rebase and grouping. It justifies the conditional Hilbert-Schmidt metric bound from 3.0163, not an identification with physical dimension.

## 4. Quaternion and Clifford bridge tests on actual sibling crossings

Use the existing R249 root evaluations e_c=eta(p,u,uc), the q-profile xi_c at child c for fixed p<q and lambda=(p-1)(q-p)/(p^2(q-1)). For c!=d, the simplex has a=<e_c,e_d>=-1/(p-1). The q-profiles at distinct child cones are orthogonal; <e_d,xi_c>=lambda*a, <e_c,xi_c>=lambda and ||xi_c||^2=lambda. Thus z_c=xi_c-lambda e_c is orthogonal to the entire local p-Haar block and ||z_c||^2=g=lambda(1-lambda). For w_c=z_c/sqrt(g), <w_c,w_d>=b=-lambda*a/(1-lambda). These relations also follow from the source-derived full radial pairing model; finite exact checks in CHECK_FLAG_BRIDGES.py verify them separately.

With J_c=e_c wedge w_c, the normalized crossing on its plane, <e_c,(J_c J_d+J_d J_c)e_c>=-2ab!=0. Thus sharing a parent projector does not imply Clifford anticommutation. For p>2 the sum J_c+J_d has squared singular values (1+a)(1+b), (1-a)(1-b), each with multiplicity two, by the symmetric/antisymmetric orthonormal combinations of e_c,e_d and w_c,w_d. They differ because a+b!=0 (lambda<1/2). The difference has (1+a)(1-b), (1-a)(1+b), also different. Multiplication by sqrt(g) gives the actual unnormalized crossing strengths. Therefore this specific rank-four sum/difference is not a single scalar multiple of an orthogonal complex structure. It is not claimed that every arbitrary complement commutator is of this sibling-sum type.

For actual rank-four complement pairs, the script groups the existing four-term expressions into two wedges, forms their exact Gram matrix G, and uses K=J G on their independent four-vector basis. Let s_i be the two squared rotation speeds. Then (s_1-s_2)^2=tr(K^4)-(tr(K^2))^2/4. The example D_2(root,0) and D_3(1,10) gives s_1+s_2=191/1024, s_1*s_2=35/4096, squared difference=641/1048576, so is not a single quaternionic complex structure. 252 rank-four pairs in the finite sample all had unequal speeds. This is not a proof of universal inequality for every rank-four complement pair.

## 5. Real sign holonomy and the G2 limitation

For three distinct children in an actual p>=3 Haar block, the existing p3cw_eta_root_pair and r249_amp_other give

    <e_c,e_d><e_d,e_f><e_f,e_c> = -1/(p-1)^3.

Sign changes of individual representatives cancel in the triple. Its negative sign obstructs an assignment of signs making all pair overlaps positive. This is a nontrivial Z2 cycle product on the *overlap graph*; not primitive-tree holonomy, not a U(1) connection, not a physically realized gauge field. The new native pair/triangle candidates merely reuse the existing amplitude identities. For p=3 the value is -1/8; for p=4 it is -1/27.

The actual rank-one ancestor expressions already exist in p3kAncestorRankExpr / p3cw_eta_rank_actual. For physical arity p=8, seven independent simplex vectors span the seven-dimensional local balanced Haar block. Their normalized rank-one projector commutators are nonzero scalar multiples of their pair wedges. The 21 pair wedges of an independent seven-vector basis span so(7). Thus the Lie algebra generated by this particular represented rank-one family is all so(7) on that block, not g2. A 3-form invariant under this full rotation group must vanish: flip the signs of one coordinate in any given triple and one outside it, using a determinant-one diagonal rotation. This is a no-go for selecting a nonzero invariant 3-form under that full group. It does not exclude a smaller derived symmetry group or a G2 stabilizer of some additional structure; no such structure has been derived. Do not equate this local rank-one Lie algebra with the as yet unclassified full complement normalizer. Zorn's nonassociative product cannot simply be the associative composition of Response operators.

## 6. Next structural question and outstanding native obligations

A bounded gapless all-grade flag operator is now available in the compatible realization, with no preferred grade or arity truncation. No physical clock or mass has been obtained. A quadratic positive form has zero as its unconstrained minimizer; with the proven zero kernel and soft modes, the unit-sphere infimum zero is not attained. Spontaneous vacuum selection does not follow. To study collective symmetry breaking next, derive the normalizer of the flag family and distinguish it from the full group of available operations; study invariant higher-order tensors or collective interactions on the same carrier without imposing the desired symmetry or vacuum. The gaplessness of this form is not a theorem about every conceivable collective coupling.

The arbitrary-pin wedge/rank formalization, full native gradient shell bridge, infinite bounded sum, 16 escape-probe pairings, and right-cone induction remain open. No new kernel PASS is claimed.
