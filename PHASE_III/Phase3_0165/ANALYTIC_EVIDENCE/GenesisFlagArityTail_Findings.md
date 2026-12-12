# Arity and grade limits of the global Omega flag operator

Baseline: `CNNA_Phase_3.0164_GlobalFlagCoupling_FullProject.zip`, SHA-256 `e65465e2f68f08783ac14c9d06d2a0e55c2fa0fb65123af0dd585014eafb4b16`. Phase 3.0164 already bounds the full all-grade form by 1024 on the compatible Response Hilbert realization. This independent estimate is about the operator-norm error of truncating **arity**, which is not bounded by the previous per-cut theorem. The same operator cannot be approximated in norm by truncating the longitudinal grades. The infinite estimates below are analytical; the native module verifies the one-edge incremental dyads and their exact energy budget.

## 1. Disentangling the flags on a single edge

Use physical arities throughout; P_1=0. Let e=(u,v=uc), C_(p,q)=[P_p(u),P_q(v)], and K(a,b)x=a<b,x>-b<a,x>. Only q>p and c<p can give C_(p,q) different from zero. The actual one-edge dyad in 3.0164 and its R248/R249 gradients give

    C_(p,q) = K(a_p eta_(p,e), R_p(v)-R_q(v)),  a_p=(p-1)/p.

R_p is the radial gradient, not a separately postulated Response state. Put rho_q(v)=R_(q-1)(v)-R_q(v) for q>=3, and interpret F_p(e)=a_p eta_(p,e) as zero unless c<p. The successive child flag [P_p(u),A_(v,q)] is K(F_p,rho_q) for q>p, and zero otherwise. The native statement identifies the theta vector as A_(v,q)eta; the radial simplification is a separate analytical identification. It also certifies that the energy of theta is the difference of the two exact one-edge angle eigenvalues.

Writing W_(p,q)=[A_(u,p),A_(v,q)], the full difference is exactly

    q>p: W_(p,q)=K(F_p-F_(p-1),rho_q);
    q=p: W_(p,p)=-K(F_(p-1),rho_p);
    q<p: W_(p,q)=0.

This is why imposing p,q<=N is equivalent to retaining q<=N in the sum of squared commutators; all p>N,q<=N are identically zero. It also exhibits the cancellation between consecutive *parent* arities rather than bounding the two stages separately.

## 2. Bessel estimates on the gradient realization

The ambient square-summable oriented edge space G is used only for estimates on the isometrically represented Response H. Edge and node families below are indexed over all of Omega, not along a chosen spine or grade.

For q>=3 let p=q-1, and Gamma_q=1/((q-2)(q-1)). The R248/R249 radial Gram gives ||rho_q(v)||²=Gamma_q, and

    <rho_q(u),rho_q(v)> = Gamma_q p^(-d)

if the deeper node is at distance d along a p-selected path; otherwise it is zero, except for the coincident diagonal. In the p-selected case the two terms with q-radial at the shallower anchor cancel. If the path has the new label q-1 but is q-selected, the surviving two q-radial terms cancel as well. If the path is not q-selected, all four terms vanish.

The node-space operator sending a basis node to the sum of its p selected children has norm sqrt(p), by disjoint children of different parents. Therefore the Gram matrix divided by Gamma_q has norm at most 1+2 sum_(d>=1) p^(-d/2)<=7 (use 1/sqrt(2)<3/4). This proves

    sum_v |<rho_q(v),x>|² <= 7 Gamma_q ||x||².

For the eta side, let S_p append to an incoming basis edge the sum of the p child edges of its endpoint, so ||S_p||=sqrt(p). Put G_p=(I-S_p/p)^(-1); its basis column at e is e+R_p(v). The matrices C_p orthogonally center the first p child coordinates at each parent, vanishing on all higher coordinates. The R249 unit evaluation is precisely the column of G_p C_p at an admissible edge: its first-edge coefficients are delta_cd-1/p and its tail is the p-radial continuation. The weighted family F_p has synthesis a_p G_p C_p, whose norm is at most 4.

For p>=3 split the parent increment into old labels c<p-1 and the new label c=p-1. Let I_old embed the old coordinates and J_p embed the single new label at every parent. With ||G_p||<=4 and

    ||S_p/p-S_(p-1)/(p-1)|| <= 2/p,
    ||G_p-G_(p-1)|| <= 32/p,
    ||(C_p-C_(p-1)) I_old|| <= 1/sqrt(p),

the old-label increment synthesis has norm at most 40/sqrt(p). For the centering estimate use the difference of projections onto the normalized constants in dimensions p and p-1, whose inner product has magnitude sqrt((p-1)/p). For the shift difference, the additional child edge defines an isometry, and the change of coefficient on the first p-1 gives the second term. The new-label synthesis a_p G_p C_p J_p has norm at most 4, and differs from J_p by an operator of norm at most 9/sqrt(p): use ||(C_p-I)J_p||=1/sqrt(p), ||G_p-I||<=4/sqrt(p), and |a_p-1|=1/p. The J_p ranges for different p are orthogonal. These are simultaneous estimates over arbitrary superpositions and both longitudinal ends.

## 3. Uniform arity tail, and its lower bound

For a fixed wedge use

    ||K(f,rho)x||² <= 2(||f||² |<rho,x>|² + ||rho||² |<f,x>|²).

Set H_N=sum_(k=1)^N 1/k and W_N=sum_(p>=3) 1/[p(max(N,p)-1)]. The radial weights telescope: sum_(q>max(N,p)) Gamma_q=1/(max(N,p)-1). In particular W_N<=H_N/(N-1)+1/N. The following contributions all bound the quadratic form of the discarded q>N terms in units of ||x||²:

* Old-label increments for q>p>=3: at most 25600 W_N, by the synthesis square bound 1600/p and the radial Bessel factor 7.
* New-label increments, first term of the wedge estimate: at most 224/(N-1), since every v has at most one new p and hence within each q the subfamilies do not repeat v. For the other wedge term, use orthogonality of the J_p ranges and squared synthesis error 81/p. Its contribution is at most 4/(N-1)+324 W_N.
* The base p=2 and the diagonal q=p each cost at most 256/(N-1), by the uniform synthesis bound 4 and the radial factor 7.

These estimates hold uniformly for finite subsets and hence pass to the full positive sum. For the all-grade operator L and its all-anchor, arity-N restriction L_N, they yield

    0 <= L-L_N,
    ||L-L_N|| <= 27000 (H_N+1)/(N-1),  N>=2.

The constant is coarse; Phase 3.0164's separate full-norm bound 1024 remains stronger for the whole operator. Taking the minimum of the two estimates is valid. In particular L_N converges in operator norm, not merely strongly. No claim is made that the logarithmic factor is necessary.

There is a matching-order lower test up to that logarithm. Use just the parent arity-two row, a fixed child of a fixed anchor, and the corresponding unit eta. For each q>N, theta=A_(v,q)eta is an orthogonal component of eta with squared norm delta_q=Gamma_q/4. The energy of the wedge on eta is exactly delta_q(1-delta_q), at least (7/8)delta_q. Summing that one row yields

    ||L-L_N|| >= 7/[32(N-1)].

This lower bound is not a spectral gap of L. The structural kernel and gapless conclusions of 3.0164 are unchanged.

## 4. A longitudinal window is different

For a finite set I of grades, write L_I for the operator obtained by retaining all arities and just those grades. The missing positive part satisfies

    ||L-L_I|| = ||L||.

Indeed for any unit x the sequence Q_h(x) is nonnegative and summable, and transport shifts its indices exactly. Thus Q_I(U^n x) tends to zero as |n| tends to infinity, while Q(U^n x)=Q(x). Apply this to approximate norm-maximizing x and use positivity for the reverse inequality. The same conclusion holds for any finite list of spatial anchors since it is contained in finitely many grades. Increasing grade windows do converge strongly, by positivity and the square-summable output coordinates, but not in norm. The bound for arity truncation necessarily leaves the full spatial carrier in place.

## 5. Verification separation

`GenesisFlagArityTail.lean` checks the child-stage difference, profile-linearity of the actual dyad, successive and first-crossing formulas, native one-edge angle energy, and finite prefix energy on 3.0164. It does not construct an ambient Lebesgue/gradient completion, prove the Bessel limits in Lean, or promote a project build. The separate exact arithmetic check covers radial Gram entries, one-edge increments, and sample tail constants. No preferred arity, clock, mass, or physical locality has been assumed.
