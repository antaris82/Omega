# Phase 3.0165 — Uniform flag bounds and the arity tail

## Scope and correction

The host confirmed 3.0164 unchanged. Its isolated 29 endpoints are to be integrated next; the 55 endpoints of 3.0163 are now registered from actual 3.0164 exports. Dot's seven arity-tail endpoints are copied without modification; two additional transverse lemmas reuse G570. No new local Lean elaboration is available. The following infinite arguments concern the compatible isometric real Hilbert/gradient realization of the named Response. Radial profiles, the totality of local Haar blocks, disjoint ambient cone supports, the global oriented tree with unique parent and countably many selected children, and the bijective longitudinal grade shift are the stated comparison premises. The infinite gradient bridge itself is not a native kernel theorem. All estimates retain the actual adjacent-anchor flag coupling, with no new arity weights. The previous claimed proof of the bound 1024 was incomplete (Claude F4); the derivation below replaces it. Dot's arity-tail findings are retained as original evidence; their opening assertion of an already proved 1024 bound is superseded by this correction.

## 1. Uniform bound on arbitrary input layers

In the ambient edge Hilbert space G, extend each Response projection by zero on H-perp. Its range is supported strictly below its anchor. Write x_k for the endpoint-grade-k component of an arbitrary input x. At grade h the parent flag family over all anchors and arities is orthogonal; the child flag family at h+1 is likewise orthogonal. Disjoint cones justify orthogonality across anchors, and nested projection differences justify it within an anchor. Two successive Bessel estimates on arbitrary finite subsets bound each of the two product orders by ||x||². Thus the sum of commutator energies is <=4||x||² on G. The same disjoint cones show that the row family T_h splits over the parent anchors; no sum over anchors of independent copies of ||x||² is needed. It kills input layers k<=h.

For r=k-h>=4 put m=r-1. Set V_(p,q)=[P_p(u),A_(v,q)] for v=uc. Only q>p and c<p contribute, and V=eta_(p,u,c) wedge theta_(p,q), eta unit, theta=a_p rho_q(v), a_p=(p-1)/p, rho_q=R_(q-1)-R_q. This follows from the one-edge dyad and stage increment identity; its gradient identification is the stated R248/R249 comparison. The native finite row estimate gives sum_p ||[A_(u,p),A_(v,q)]x||² <=4 sum_p ||V_(p,q)x||². For finite initial windows the boundary term is positive and can be dropped. Monotone exhaustion justifies the infinite inequality.

At fixed p and parent u, the eta restrictions to layer k have Gram p^(-m)(I-11^T/p). The first-edge coefficients are delta_cd-1/p; each extra level multiplies their amplitudes by 1/p and replicates each p times. Since the matrix I-11^T/p is an orthogonal projection, the frame analysis squared norm is at most p^(-m) on arbitrary x_k. Parent cones are disjoint, so the bound holds simultaneously over u,c. The child cells are orthogonal; their total theta square norm is lambda(p,infinity)=(p-1)/p²<=1/p. This bounds the eta-sample term of the wedge estimate by sum_(p>=2) p^(-r)||x_k||².

For the other term, a radial restriction R_s on the m-th layer below v has norm square s^(-m). The inner product of R_(q-1) and R_q on that layer is q^(-m), by inclusion of the selected paths. Hence ||rho_q^(m)||²=(q-1)^(-m)-q^(-m). For fixed p,q, child cones are disjoint across the entire cut, so sum_(u,c) |<theta,x_k>|² <= [(q-1)^(-m)-q^(-m)]||x_k||², since a_p<=1. Sum over 2<=p<q. The finite sum sum_(q=3)^M (q-2)(b_(q-1)-b_q) equals sum_(p=2)^(M-1) b_p-(M-2)b_M, b_p=p^(-m). The boundary tends to zero for m>1. Thus the theta-sample term is bounded by sum_(p>=2) p^(-m)||x_k||². The inequality ||a-b||²<=2(||a||²+||b||²) and the row factor 4 give

    ||T_h x_k||² <= 8 sum_(p>=2) [p^(-r)+p^(-(r-1))] ||x_k||².

This is an arbitrary-layer bound, not an estimate of a single block. By integral comparison, sum_(p>=2) p^(-s)<=2^(-s)(1+2/(s-1)). For r>=4 the resulting bound is <=(17/6)2^(-(r-4)). Use the rational majorant a_r=2 for r=1,2,3, a_r=(12/7)(5/7)^(r-4) for r>=4, zero otherwise. Indeed (12/7)^2>=17/6 and (5/7)^2>=1/2. Its sum is 12. For finite input layer sums, triangle and weighted Cauchy-Schwarz give ||T_h x||² <=12 sum_r a_r||x_(h+r)||²; summing h yields Q(x)<=144||x||². The bounded single-cut maps and convergence of the layer decomposition allow passage to arbitrary x, or use positive finite output truncations first. Thus L=T*T is bounded on H, 0<=L<=144 I. This supersedes 1024, without using the unproved older layer step. The bound is not sharp. Its native gradient bridge and infinite sum remain open.

## 2. Removing the logarithm from the uniform arity tail

Use Dot's exact differences (physical arities): for q>p, W_(p,q)=[A_(u,p),A_(v,q)]=K(F_p-F_(p-1),rho_q); for q=p, W_(p,p)=-K(F_(p-1),rho_p); for q<p, zero. F_p(e)=a_p eta_(p,u,c), zero if c>=p; F_1=0. Thus the discarded arity terms are exactly q>N. Dot's O(log N/N) proof uses separate old-label synthesis bounds. The following joint synthesis retains the orthogonality of the parent centering increments and improves the order to O(1/N).

Let S_p be the ambient edge shift sending an edge to the sum of its p selected child edges. For any n>=0, (S_p^n)^* S_q^n=min(p,q)^n I: each target edge has a unique ancestor n edges earlier, and two selected descendant sets of the same starting edge intersect in precisely the min(p,q)^n paths. This includes different starting grades. In particular ||S_p||=sqrt(p). Put G_p=(I-S_p/p)^(-1). At each parent, C_p projects onto the balanced first p child coordinates; C_1=0. The flags C_p are nested and B_p=C_p-C_(p-1) are pairwise orthogonal projections on the full edge carrier. These C_p are ambient coefficient projections, not the Response sector P_p. As verified by the actual eta radial columns, F_p(e)=(M_p)e with M_p=a_p G_p C_p. Define M_1=0 and D_p=M_p-M_(p-1).

For p>=3,

    D_p=a_p G_p B_p + (a_p G_p-a_(p-1)G_(p-1))C_(p-1).

For p=2 only the first term occurs. Since ||a_pG_p||<=1+1/sqrt(p)<=2 and ||G_p||<=4, the resolvent identity and the exact shift difference ||S_p/p-S_(p-1)/(p-1)||=1/sqrt(p(p-1)) give

    ||a_pG_p-a_(p-1)G_(p-1)|| <= 8/sqrt(p(p-1))+4/[p(p-1)] <=10/sqrt(p(p-1)).

The shift difference square is (p-1)(1/p-1/(p-1))²+1/p²=1/[p(p-1)]. No assumption of independence of the full G_p ranges is made. For a fixed n, the operators S_p^n B_p have mutually orthogonal ranges, by the mixed-shift identity and B_p B_q=0. Consequently synthesis of sum_p a_p(S_p/p)^n B_p y_p has norm <=2^(-n/2) in the Hilbert direct sum of the y_p. Summing n bounds the first synthesis by 1/(1-1/sqrt(2))<4. The second synthesis has norm <=sqrt(sum_(p>=3)100/[p(p-1)])=sqrt(50)<8 by Cauchy-Schwarz. Thus the joint D_p synthesis norm is <12, giving

    sum_(p,e) |<D_p e,x>|² <=144||x||².

A different bound is needed for the norms of the columns, not just their frame bound. For an old label c<p-1, ||B_p e_c||²=1/[p(p-1)] (normalized last-coordinate contrast). Hence ||D_p e_c||<=12/sqrt(p(p-1)). For any fixed edge e, at most one base/new-label column occurs; it is F_p(e), of norm <=1. All earlier columns vanish. Summation gives sum_p ||D_p e||²<=1+144/2=73, uniformly in e.

For q>=3, rho_q(v) has full square norm Gamma_q=1/[(q-2)(q-1)]. Dot's radial Gram identity gives the frame bound sum_v |<rho_q(v),x>|² <=7 Gamma_q||x||²: the normalized Gram equals I plus the sum of selected ancestor/descendant shifts at distances n>=1 weighted by (q-1)^(-n), whose norms are (q-1)^(n/2). The bound 1+2 sum_(n>=1)2^(-n/2)<7 follows directly. Each child v has one parent, so there is no multiplicity in this sum.

Now for fixed q sum the wedge bound ||K(f,rho)x||²<=2(||f||²|<rho,x>|²+||rho||²|<f,x>|²) over all edges and p<q. The first term uses 73 times the radial frame bound; the second uses the joint D_p Bessel bound 144. The diagonal p=q uses ||F_(q-1)(e)||<=1 and synthesis norm <=2. Thus the total discarded energy of that q is at most

    2(73*7 + 144 + 7 + 4) Gamma_q ||x||² = 1332 Gamma_q ||x||².

All estimates are uniform for finite subfamilies. Sum q>N and use sum Gamma_q=1/(N-1). This proves, on the same compatible realization,

    7/[32(N-1)] <= ||L-L_N|| <= min(144,1332/(N-1)).

The lower bound is Dot's binary-row witness: each omitted child cell has square norm Gamma_q/4 and wedge energy delta(1-delta)>=7 Gamma_q/32 on the unit eta. The arity tail therefore has order 1/N (upper and lower), not merely an upper bound with a logarithm. The proof uses the actual arity-flag order and does not select an arity as physical. Neither upper constant is sharp. The operator norm estimates are analytical, not kernel-verified infinite sums.

## 3. Longitudinal exhaustion and essential spectrum

The oriented grade translation U is a bijection of parent-child edges and preserves physical arity and child labels. By the actual transport covariance of the individual flag operators (ff_flag_cell_transport, ff_flag_form_transport), it permutes the full family of summands, including all arities and grades. Finite sums over arbitrary finite subsets are carried bijectively to finite sums; their supremum is unchanged. Hence Q(Ux)=Q(x), U*LU=L. This step requires the global grade action on the comparison carrier; it is not asserted as a newly elaborated native theorem.

For finite grade set I, Q_I(U^n x)->0 because the nonnegative sequence of grade energies of x is summable. Taking unit x with Q(x) arbitrarily close to ||L|| proves ||L-L_I||=||L||; positivity supplies the other bound. Increasing exhaustive windows converge strongly, since 0<=L-L_I<=144 I and ||(L-L_I)x||²<=144(Q(x)-Q_I(x)). Thus arity exhaustion and longitudinal exhaustion genuinely differ.

U acts as a bilateral grade shift on the ambient edge carrier. Finite grade support approximation gives <x,U^n y>->0 for |n|->infinity. A nonzero finite-dimensional U-invariant real subspace is impossible: for an orthonormal basis of it, all coordinates of U^n x would tend to zero despite fixed norm. Since spectral projections of L commute with U, every nonzero spectral projection is infinite rank, and sigma(L)=sigma_ess(L) (essential spectrum excludes isolated eigenvalues of finite multiplicity). A translated binary probe with positive form energy also disproves compactness. This proof uses neither a physical clock nor a mass interpretation.

## 4. Higher-order obstruction and structural symmetries

Let T be the joint commutator analysis into the Hilbert direct sum. Dot's unit soft modes x_a have ||Tx_a||²<=27/(a-1) and trivial kernel under the stated Haar totality. For ANY continuous nonnegative functional Phi of the joint analysis outputs, continuous at zero with Phi(0)=0, inf_(||x||=1) Phi(Tx)=0. No positive lower gap on the unit sphere can be generated by such a functional alone. In particular the unweighted fourth-order invariant sum_e,p,q ||W_(e,p,q)x||^4 is <=Q(x)^2 and has zero infimum; since it vanishes only at Tx=0 it has no unit minimizer. This does not rule out functionals depending independently on other Response variables, on discontinuous/nonuniform rescalings, on nonlinear constraints, or on an interacting vacuum. The functional is a mathematical example, not a uniquely derived dynamics. Its invariance under the flag-family preserver follows by permutation of the summands, but no full symmetry group of L is asserted.

For oriented tree automorphisms which preserve the anchored arity flags, each first-p child set must be preserved (up to the corresponding target parent). An order-preserving bijection of the nested flag indexed by physical arities fixes the minimal element and its successive positions. Under the gradient support identification this implies the child-label permutation is at most a swap of labels 0 and 1, all labels >=2 fixed. Conversely any existing oriented-tree automorphism with these local permutations preserves the flags on the comparison carrier and thus Q. This class includes longitudinal shifts and any allowed finite local binary swaps; existence of arbitrary infinite assignments on the particular rootless carrier is not assumed. The operator normalizer and the full energy symmetry group can be larger; for instance any isometry commuting with L preserves its quadratic form without necessarily permuting the individual flags. No identification of the operational group with either symmetry group.

## 5. Algebraic corrections and status

The transverse residual of an angle mode is killed by the base projector (G570 omegaHaarAngleTransverse_projector_zero); hence it pairs to zero with every base-fixed vector, not just its own eta. The two native candidates state this general implication and its sibling instance. The previous Clifford calculation applies on the given sibling family using this orthogonality; no universal anticommutation claim. The negative Bargmann triangle is a sign-gauge-invariant local frame cycle, not holonomy until a transport connection has been specified. The global rank-four anchor classification remains open natively. The 16 escape-probe pairings and right-cone induction are unchanged outstanding obligations.

No mass, spontaneous symmetry breaking, physical spacetime or event selection has been derived. The new infinite bounds are conditional mathematical proofs in the gradient realization; the seven Dot endpoints are externally isolated kernel checked, the two new Lean lemmas are unelaborated. The next host run integrates the 29 confirmed 0164 targets and audits the 9 detached targets.
