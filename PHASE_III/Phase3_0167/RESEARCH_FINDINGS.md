# Phase 3.0167 — Explicit binary exterior feedback and normalized participation

## Scope and host status

Unpatched 3.0166 passed the host incremental integration of the two 0165 modules (9 indexed targets; 13 actual exported theorem records and graph counts N=10, T=172, V=365) and isolated verification of the two 0166 modules (18 targets, 139 enumerated constants). All 18 profiles are bound to actual source and log hashes; the exact integration graph is appended with no repeated graph rows. Dot's seven original regional feedback statements are retained byte-identically as detached source with the original validation log; their proof evidence is on 3.0165, not a local full build. Three additional named-carrier wedge identities are unelaborated candidates. No local Lean executable is available.

Every infinite assertion here is on the SAME compatible isometric real Hilbert/gradient realization of the named Response as 0166, with the exact radial R248/R249 identities, full Haar block decompositions and bijective longitudinal transport. The infinite gradient bridge itself is not a native kernel theorem. All-grade flag operator L is the existing positive sum of squared edge flag commutators, bounded by 144. The adjacent-anchor construction and the label-ordered arity flag are retained. The shifted parameter s is a regularization parameter, not physical time or frequency. No mass, vacuum selection, or physical dynamics is derived.

## 1. Corrections and earlier constants

For the 0166 regional coercivity proof explicitly require (i) the compatible gradient realization, (ii) the closed orthogonal sum of all p-Haar blocks of the selected cone equals ran P_p(u), and (iii) distinct (w,c,q) and parent flag cells are distinct summands of the nonnegative Q. For the wedge estimate the actual theta is A_(v,q)eta; hence <eta,theta>=||theta||^2. The finite generic wedge lower candidate uses this equality and the unit hypothesis explicitly. The regional result is domination L>=c_p P on all H; it does not assert invariance, a spectral gap of a restriction, or dynamical stability.

For s>0, L+sI >= c_p P+sI > 0, so inverse order applies to these strictly positive operators. Compressing the result gives P(L+sI)^(-1)P <= P/(s+c_p). Never invert c_p P on all H. The compressed static limit exists strongly and is uniformly bounded, not necessarily norm convergent. At fixed p the norm of the normalized response tends to zero. This supplies no global lower gap.

The previous finite-family constant is independently recalculated at the scalar level by CHECK_FULL_FEEDBACK.py: (7/16-27/127)/(64+16*128/lambda_128)=457/68719606784. Its residual argument is the one in 0166, and the new individual witness below supersedes it for the binary cut. Dot's separate certificate uses a=513 and only 7/64 as the lower energy of the binary mode, so its smaller bound 29/831635093520 is consistent, not a contradiction.

For completeness the 832 tail constant can be reconstructed without an independent host check. On the ambient oriented edge space set a_p=1-1/p, H_p=S_p/p, G_p=(I-H_p)^(-1), M_p=a_p G_p C_p, where C_p centers the first p child coordinates, C_1=0, M_1=0. The exact unique-parent counting identities give ||H_p||=1/sqrt(p), ||H_p-H_(p-1)||=1/sqrt(p(p-1)). Thus ||G_p||<=7/2, ||a_p G_p|| is at most 1+1/sqrt(p)<=7/4. The resolvent difference, including the scalar change a_p-a_(p-1), gives ||a_p G_p-a_(p-1)G_(p-1)|| <= [49/8+(7/2)/sqrt(p(p-1))]/sqrt(p(p-1)) <= 8/sqrt(p(p-1)) for p>=3. For p=2 the residual term is zero. Split M_p-M_(p-1) into a_p G_p B_p and this difference times C_(p-1), where B_p=C_p-C_(p-1) are mutually orthogonal projections. For a finite family of input vectors, the n-th continued B_p contributions are mutually orthogonal by (S_p^n)^* S_q^n=min(p,q)^n I. Their total synthesis norm is bounded by sum_n 2^(-n/2)<=7/2. The residual synthesis is bounded by sqrt(sum_{p>=3}64/[p(p-1)])=sqrt(32)<6. Hence joint squared synthesis norm <100. On a fixed old-label basis column e, ||B_p e||=1/sqrt(p(p-1)) (the normalized rank-one centering difference). Thus the increment column norm <=(7/4+8)/sqrt(p(p-1))<=10/sqrt(p(p-1)). The sole new/base-label column has norm <=1. Summing squared column norms gives <=51. For fixed child arity q, the radial Gram factor <=1+2 sum_{d>=1}(q-1)^(-d/2)<=6. Because each child v has one parent, the first term of the squared wedge estimate for the off-diagonal rows is <=51*6*Gamma_q, the second <=100*Gamma_q; on the diagonal use ||F_(q-1)||<=1 for each column, ||M_(q-1)||<=2 for the synthesis, giving 6+4. The two-term wedge estimate gives 2(51*6+100+6+4)=832. Sum Gamma_q=1/(N-1) for q>N. All estimates are first for finite families, then monotone exhaustion. This is a repeated analytical derivation with explicit constants; independent host validation of the full gradient assumptions and these bounds is still needed.

## 2. A specified nonreducing binary sector

Let u be any spine node. Write e_(a,c)=eta_(a,u,c), and take x=e_(2,0), y=e_(3,0)-e_(3,1), z=y-(3/2)x. Their full radial profiles give ||x||^2=1, ||y||^2=3, <x,y>=3/2. In the p=2 Haar decomposition of P=P_2(u), y has root component (3/2)x. All proper descendant Haar pairings vanish because y is radial on each reached binary descendant cone, with equal arm pairings for both children; the block coefficients sum to zero. Unreached blocks have disjoint support. Thus Py=(3/2)x, Pz=0 and ||z||^2=3/4. These identities are analytic on the specified realization, not newly native scalar certificates.

Let Gamma_q=1/[(q-2)(q-1)], q>=3. For a single edge u->uc=v set H_a(v)=incoming basis edge at v + R_a(v). The actual profile bookkeeping is

    F_p(c)=a_p sum_{i<p} (delta_ci-1/p) H_p(ui),  a_p=(p-1)/p,
    F_p(c)=0 if c>=p; F_1=0,
    rho_q(v)=R_(q-1)(v)-R_q(v).

The parent increment f is F_p-F_(p-1) for p<q, and -F_(q-1) for p=q; p>q is zero. Then the actual flag commutator is f wedge rho_q. In particular every column norm and cross pairing can be obtained from the incoming-edge plus full-tail Gram, not a finite-depth Dirichlet matrix.

For an input h=sum_i t_i H_a(ui) (t_i=0 for i>=a), define T_p=sum_{i<p}t_i and G_(p,a)=max(p,a)/(max(p,a)-1). For c<p,

    <F_p(c),h> = a_p G_(p,a)(t_c-T_p/p),
    <rho_q(uc),h> = t_c[(max(q-1,a)-1)^(-1)-(max(q,a)-1)^(-1)],
    ||rho_q||^2=Gamma_q, ||F_p||^2=a_p^2,
    <F_p,rho_q>=a_p^2 Gamma_q  (p<q),
    <F_p,F_(p-1)>=a_(p-1)^2  (c<p-1).

The last identity follows by summing the centered coefficients over the old p-1 arms with arm Gram p/(p-1). For a new label the old F column is zero. For p=q the signed F column gives the diagonal row, and its sign cancels from paired energies. All of these identities follow from <H_a(ui),H_b(uj)>=delta_ij (1+1/(max(a,b)-1)) and the radial Gram; see the original FULL_INTERACTION.py in 0163.

The paired wedge energy for x,y is exactly

    ||f||^2 <rho,x><rho,y> + ||rho||^2 <f,x><f,y>
      - <f,rho>(<rho,x><f,y>+<f,x><rho,y>).

A native candidate records this identity, its square completion and the wedge lower bound, but not the full infinite coefficient.

### 2.1 Summation over grades

All grades strictly before u kill x under every flag commutator. On its spine ancestor path x belongs to both binary sector projectors at the unique edge leading to u; higher flag increments kill it. Off-path edges have disjoint support or an identically zero product on x. This is the geometric use of the existing binary-past-dark result, not a claim that arbitrary inputs have zero past coupling.

At u, x has arm coefficients (1/2,-1/2) for arity 2, and y has (1,-1,0) for arity 3. At a proper binary descendant w at depth d>=1, the restrictions below w are signed multiples 2^(-d) R_2(w) and 3^(-(d-1)) R_3(w), respectively, with matching signs determined by the first label. Only these 2^d common binary descendant anchors can contribute to the cross pairing. For the x-energy, the grade multiplier for the radial test is 2^(-d); for the xy pairing it is 3^(-(d-1)). Sum over d>=1: the factors are 1 and 3/2. Here the radials R_a are ambient bookkeeping vectors, not asserted to be named Response vectors. Every flag commutator is extended by zero to the ambient gradient complement; on ambient inputs its wedge formula gives precisely that extension because both wedge vectors are in the Response realization. This permits evaluation of the local radial pairings. Absolute summability of the full bilinear sum follows by Cauchy-Schwarz from bounded Q.

For each q, write Q_q^u for the sum over p and child labels at a single parent u. The full-grade contribution for z is therefore

    b_q = Q_q^u(x,y)-(3/2)Q_q^u(x,x)
           +(3/2)[Q_q^u(R_2,R_3)-Q_q^u(R_2,R_2)].

Here Q_q^u(v,w) denotes the bilinear pairing of actual flag outputs, not the quadratic form evaluated on v+w. For radial R_a the arm coefficients are 1/a on the first a labels. The formulas of section 2 applied to these four tests give the following explicit row reductions for q>=4, writing G=Gamma_q:

| Parent p | Contribution after summing all child labels and all grades |
|---|---|
| 2 | -G^2/16 |
| 3 | G(13G-36)/144 |
| 4<=p<q | 0 |
| p=q | 0 |
| p>q | 0 |

For independent reproduction, the parent row uses the following finite label groups: for p=2 labels 0,1 with only the new F_p; p=3 labels 0,1 with old F_2 and new label 2 with old zero; p>=4 labels 0,1,2 with both stages, p-4 other old labels, and one new label. The diagonal q has labels 0,1,2 plus q-4 others with only the negative old F_(q-1). Subtract the x-energy with coefficient 3/2 at the root and use the radial pair-minus-energy with coefficient 3/2. Substitution of the listed scalar Gram identities gives the row table; CHECK_SYMBOLIC_ROWS.py verifies it symbolically in p,q,G, including all label multiplicities. It is not a fit to sample q values. For q=3 the root test is 21/32-(3/2)(7/16)=0 and radial pair-minus-energy is -1/16, hence b_3=-3/32.

Thus b_q=-Gamma_q/4+Gamma_q^2/36 for q>=4. Since sum_{q>=4}Gamma_q=1/2 and sum_{q>=4}Gamma_q^2=2 zeta(2)-13/4, the FULL operator coefficient is

    b=<z,Lx>=-7/32+(pi^2/3-13/4)/36.

The series expression is the primary constructive scalar statement; the pi expression is an ordinary classical identity for zeta(2), not a newly formalized constant. CHECK_FULL_FEEDBACK.py independently computes the rows from the archived exact atom Gram for q=3..12 and checks grade scaling through depth 3 for q=3,4,5. It does not replace the symbolic and geometric proof.

### 2.2 Rational feedback certificate

Gamma_q<=1/6 for q>=4, so sum Gamma_q^2<=1/12 and |b|>=187/864. For B=(I-P)LP, |b|<=||z|| ||Bx||. Therefore

    ||Bx||^2 >= 34969/559872, ||[L,P]||^2 >= 34969/559872.

The exact b gives ||Bx||>=0.25131... . This proves P_2(u) itself does not reduce the FULL operator for every spine u. It is not just a finite witness-family disjunction. Define D=L_QQ, Q=I-P and F_s=B*(D+sI)^(-1)B. By 0<=D<=144 I,

    <x,F_s x> >= 34969/[559872(144+s)] > 0.

The true regional inverse differs from the inverse of A=L_PP+sI by a nonzero positive operator. Dot's block identity gives normalized operator norm difference >= s*(34969/559872)/(144+s)^3. These are quantitative lower bounds, NOT the exact Schur coefficient. Its exact evaluation and the native full-Hilbert bridge remain open.

Also, S_s=A-F_s is the inverse of the compressed resolvent and satisfies S_s>= (c_2+s)I_P by inverse order on shifted operators. Hence 0<=F_s<=L_PP-c_2 I_P. As s decreases F_s increases, so it has a bounded strong limit F_0; <x,F_0 x> >= 34969/(559872*144)>0. No inverse of the full L at zero is required. This is a nonzero static exterior correction, not a physical inertia parameter.

## 3. Degree-zero participation: dilution under translation

Use the existing T analysis into the Hilbert direct sum of all flag outputs, with T* T=L and ker T=0. For x!=0 define I(x)=sum_j||T_j x||^4/(sum_j||T_j x||^2)^2. It is positive, <=1, homogeneous of degree zero and invariant under the longitudinal transport, since the latter reindexes all flags bijectively and transports their outputs isometrically.

For any fixed nonzero x and m>=1, take y_k=sum_{r=0}^{m-1} U^(rk)x. To establish the limit, truncate Tx to a finite set of grades. For sufficiently large k the m translated output packages have disjoint grade supports, and each has the same l2 and l4 norms. The residual in the l2 direct sum is at most m times the truncation error (and also controls the l4 norm, by l4<=l2). For fixed m, take k to infinity and then let the truncation error tend to zero. This proves Q(y_k)->m Q(x) and sum_j||T_j y_k||^4->m sum_j||T_j x||^4. In particular y_k!=0 eventually and I(y_k)->I(x)/m. Normalization of y_k does not change I. Thus inf_{||y||=1} I(y)=0, unattained because ker T=0. Minimizing this specific degree-zero invariant cannot select a normalized localized vacuum; it rewards dilution of coupling over separated packets. This does not exclude other degree-zero functionals, maximization of I, or additional genuine structure. No event rule or symmetry breaking is posited. The result uses transport equivariance and summability, not a physical time variable.

## 4. Status and open obligations

Native: seven Dot theorems (original isolated evidence retained) plus three unelaborated generic wedge identities. Infinite coefficient, exterior feedback and participation theorem are analytic under the compatible realization. The local profile rows are exact rational/symbolic checks; the infinite representation, exact Schur inverse, finite native regional frame/row lower bound, global rank-four anchor classification, native 16 escape-probe pairings, right-cone induction and full flag normalizer remain open. No new local Lean or Lake build is claimed.
