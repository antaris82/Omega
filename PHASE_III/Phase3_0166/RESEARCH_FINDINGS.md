# Phase 3.0166 — Regional coercivity and spectral feedback

## Scope and status

The host report confirms the 29 endpoints of 0164 integrated and the 9 endpoints of 0165 isolated, with the metadata-only patch. The stale lexical-inventory binding, not merely a timeout, caused the delivered CLEAN_VERIFY failure. This delivery retains the patch and refreshes the exporter hash binding when registering the four 0164 modules. Dot's spectral-readout module is byte-identical to the supplied source and its 14 isolated axiom profiles are retained. The new finite cut-budget module is an unelaborated candidate. No local Lean executable is available.

All infinite statements below use the same compatible isometric real Hilbert/gradient realization of the named Response as 0165, with the exact R248/R249 radial identities, full Haar block decompositions, unique-parent oriented tree, and longitudinal reindexing. These are comparison premises, not a new native carrier or a kernel theorem of the full infinite realization. No physical time, inertia, mass, or event law is assumed. The operator is exactly the existing all-grade adjacent-anchor flag sum L=T*T, not the primitive graph Laplacian. The choice of adjacent anchors and the label-ordered flags are existing structural choices, not a uniquely derived dynamics. The minimal arity 2 is built into r248Arity; the local binary swap is residual symmetry of that convention, not emergent arity selection.

## 1. Explicit finite double Bessel

For each finite grade-h anchor family and a fixed maximum physical arity m, the top sector projections have disjoint ambient edge supports at distinct anchors: distinct nodes of the same grade cannot be ancestors of each other and their descendant cones are disjoint by the unique parent property. For any one anchor the nested flag telescopes to the top sector and its cells are pairwise orthogonal. Thus the sum of squared flag projections over that finite family is bounded by the input energy. Repeat for grade h+1. For the two finite families A_i,B_j, the sum of ||A_i B_j x||^2 is at most sum_j ||B_j x||^2 <= ||x||^2, and the reverse order has the same bound. The parallelogram inequality bounds the double sum of squared commutators by 4||x||^2. Non-parent edges vanish by disjoint support, so the complete sum gives the per-grade bound. This fills the explicitly stated near-layer premise of 0165 in the compatible realization. The new native candidate `GenesisCutBudget` proves the finite rectangular budget from an explicit list of pairwise disjoint actual top sectors; it does not assert a new grade enumeration or an infinite sum.

## 2. Positive regional lower energy for the SAME global operator

For physical p>=2, fix any actual anchor u and P=P_p(u). In the compatible realization, let eta_(p,w,c) be the unit one-edge R249 readout at any anchor w. For q>p and v=wc with c<p, V_(p,q)=[P_p(w),A_(v,q)] is K(eta,theta), with theta=A_(v,q)eta and delta_(p,q)=||theta||^2=<eta,theta>=(p-1)^2/[p^2(q-2)(q-1)]. Put z=theta-delta eta; z perpendicular eta, ||z||^2=delta(1-delta). Thus ||Vx||^2=||z||^2|<eta,x>|^2+|<z,x>|^2. Telescoping in the parent flag V=sum_(i=2)^p W_(i,q) and finite Cauchy-Schwarz imply sum_i||W_(i,q)x||^2 >= ||Vx||^2/(p-1). This is a lower bound, not a reverse use of the old row upper bound.

The child increment energies telescope: sum_(q>p) delta=(p-1)/p^2 and max delta=(p-1)/p^3. Hence sum_(q>p) delta(1-delta) >= (1-(p-1)/p^3)(p-1)/p^2. Sum over c<p at w; the unit eta form the regular simplex with frame constant p/(p-1). Sum over the selected p-descendants w of u, including u. These local p-Haar spaces are orthogonal and their closed sum is ran P_p(u). Each retained term is a distinct oriented edge and flag pair of the nonnegative full sum. Therefore

    L >= c_p P_p(u),   c_p=(1-(p-1)/p^3)/(p(p-1)).

It holds on all of H, not just for x in ran P. In fact summing over every w of Omega gives the same bound on the closure of the all-anchor p-Haar direct sum, assuming the fixed-p orthogonality. For arity truncation N>p the identical proof, retaining p<q<=N, gives

    L_N >= c_(p,N) P, c_(p,N)=c_p (1-(p-1)/(N-1)).

No arity is declared privileged. The p=2 value is 7/16 (the single first child-flag term is 7/64; the sum of that first term over both children is 7/32, not the full estimate).

## 3. Regional spectral weight and shifted readout

For s>0, inverse order for bounded positive operators, the preceding domination and L<=144 I give on ran P

    s/(144+s) I_P <= M_s(P)=s P(L+sI)^(-1)P <= s/(c_p+s) I_P.

This is uniform over the entire infinite-dimensional fixed finite-arity sector. For p=2,s=1/8 it gives 1/1153 <= m_s <= 2/9; Dot's 8/15 is the read of a single term and cannot equal the full binary read at that parameter. These are bounds, not an evaluation of m_s.

For spectral projection E_t=1_[0,t](L), c_p E_t P E_t<=E_t L E_t<=t E_t. Since ||P E_t P||=||E_t P E_t||, every unit x in ran P satisfies mu_x([0,t])<=min(1,t/c_p). Also integral lambda^(-1) d mu_x <=1/c_p by monotone convergence of the compressed resolvent. In particular S_s=P(L+sI)^(-1)P increases strongly to a bounded positive S_0 on ran P with 1/144 I<=S_0<=1/c_p I. Its inverse is well defined there; the effective Schur energy is >=c_p. This does not claim existence of a bounded global L^(-1), nor norm convergence of the unnormalized S_s at zero. s is a regularization parameter, not physical frequency.

No corresponding bound is uniform over all arities: the high-label x_a in ran P_a(u) have Q(x_a)<=27/(a-1), so by Jensen m_s(x_a)>=s/(s+27/(a-1))->1 at every fixed s>0. Thus sup_p ||M_s(P_p(u))||=1, while each fixed p converges uniformly to zero as s->0. Global softness and regional coercivity are compatible.

The normalized arity-read error can be strengthened in a fixed sector. For N>p, inverse order and the resolvent identity give

    ||M_s^(N)(P)-M_s(P)|| <= min(s/(s+c_(p,N)), delta_N/(s+delta_N), delta_N/sqrt((s+c_(p,N))(s+c_p))).

For the last bound, ||(L+s)^(-1)P||^2<= (1/s)||P(L+s)^(-1)P||<=1/[s(s+c_p)], and similarly for L_N; use the two-sided resolvent identity. In particular this normalized error tends to zero uniformly in s>0 for each fixed p. It does not establish uniform convergence of sharp global spectral projections at a band edge.

## 4. Genuine full-operator exterior feedback: finite witness family

The scalar global commutant theorem already implies at least one actual cut does not reduce L, since L is nonzero, gapless and injective and therefore cannot be scalar. Here a finite explicit family and a quantitative bound avoid an infinite existential argument. Fix any anchor u and physical a=128. Form the family F consisting of P_2(u), P_2(u0), P_3(u0), P_a(u), and P_a(uc),P_(a+1)(uc) for every 0<=c<a (260 projections). No individual nonreducing member is selected by this proof.

Let epsilon=max_(P in F)||[L,P]||. By the actual crossed-meet identity (p3qm_crossed_meet, p3qd_feed_pair), for one edge the rank-one readout projection R_c=|eta_c><eta_c| equals (P_p(u) P_(p+1)(uc) P_p(u)-P_p(uc))/lambda_p, lambda_p=(p-1)/p^3, since eta has unit norm. Consequently ||[L,R_c]||<=4 epsilon/lambda_p. For e=eta_c write r_e=<e,Le>. Then ||Le-r_e e||<=4 epsilon/lambda_p. For the binary eta_2,0 this residual is at most 32 epsilon. For the arity-a readouts e_c it is <=4 epsilon/lambda_a. Selfadjointness gives |r_e-r_f||<e,f>|<= residual_e+residual_f. The a-sibling overlap is -1/(a-1); the cross-arity root overlap <eta_2,0,e_0>=a/[2(a-1)]>=1/2, by the first-edge coefficients and radial Gram (exact checks supplied). Therefore |r_c-r_0|<=8(a-1)epsilon/lambda_a, and |r_0-r_binary|<=(64+8/lambda_a)epsilon.

The normalized high contrast x_a=(e_(a-2)-e_(a-1))/||e_(a-2)-e_(a-1)|| has Q<=27/(a-1). By the triangle inequality and ||e_(a-2)-e_(a-1)||>=1, ||(L-r_0)x_a||<=(8+16(a-1))epsilon/lambda_a. The binary readout is in ran P_2(u), hence r_binary>=7/16. Combining bounds yields

    epsilon >= epsilon_*=(7/16-27/127)/(64+16*128/lambda_128)>0.

This is an explicit lower bound on the maximum full-operator commutator norm over the stated finite family, not a computed matrix coefficient. It is independent of the arity cutoff. For a selfadjoint L and any orthogonal P, ||[L,P]||=||(I-P)LP||. For the maximizing cut, let D=(I-P)L(I-P) on the exterior, B=(I-P)LP. The actual Schur feedback F_s=B*(D+sI)^(-1)B satisfies

    ||F_s|| >= epsilon_*^2/(144+s)>0.

Writing A=L_PP+sI_P, the normalized resolvent read differs from the inverse of the compressed operator by s[(A-F_s)^(-1)-A^(-1)]. Inverse order or the variational expansion gives this positive difference >=s A^(-1) F_s A^(-1), hence its norm >=s epsilon_*^2/(144+s)^3. This proves nonzero full-operator feedback for at least one explicitly finite candidate family and all s>0. Finding the actual maximizing member or an individual numerical coefficient remains open. No term-wise noncommutation was silently substituted for noncommutation of the sum.

## 5. Cleaner arity-tail constant

The 0165 derivation of 1332 can be checked directly, and tightened without altering L. With notation of 0165, ||G_p||<=7/2 and ||a_p G_p||<=7/4 follow from p>=2 and the geometric resolvent series. By the resolvent identity and the exact shift difference, for p>=3,

    ||a_p G_p-a_(p-1)G_(p-1)|| <= (49/8 + (7/2)/sqrt(p(p-1)))/sqrt(p(p-1)) <= 8/sqrt(p(p-1)).

The mutually orthogonal B_p continued by equal-length shifts give joint first-increment synthesis norm <=7/2. The residual increments have joint synthesis <=sqrt(sum 64/[p(p-1)])=sqrt(32)<6. Hence joint D_p synthesis norm <10, Bessel bound 100. For each fixed edge e, the old-label column bound is (7/4+8)/sqrt(p(p-1))<=10/sqrt(p(p-1)); the sole base/new column has norm <=1. Thus sum_p||D_pe||^2<=51. The normalized radial rho_q frame has bound <=6, since 1+2 sum_(n>=1)2^(-n/2)<=6 (1/sqrt2<=5/7). As in 0165 the fixed-q off-diagonal wedge terms cost at most 2(51*6+100)Gamma_q and the diagonal at most 2(6+4)Gamma_q. Summing Gamma_q gives

    7/[32(N-1)] <= ||L-L_N|| <= min(144,832/(N-1)).

The lower bound follows directly from the actual binary stage row on unit eta: delta_(2,q)=Gamma_q/4, delta<=1/8, W_(2,q) energy delta(1-delta). These are analytical estimates under the same realization, not new kernel results. The improved constant is a bound, not the norm.

## 6. Nonlinear scope and remaining fronts

The earlier soft-mode obstruction only applies to functions of T x continuous at zero and vanishing there. Degree-zero normalized functionals, e.g. participation ratio sum ||W_i x||^4/Q(x)^2 and the direction Tx/||Tx||, are not excluded. They are defined on nonzero x because ker T=0, but uniform continuity with respect to the unnormalized coupling data near zero is not automatic. No new preferred vacuum or symmetry breaking is inferred. Full flag normalizer, global rank-four anchor classification, native 16-pairing escape matrix, right-cone induction, and native infinite gradient bridge remain open.
