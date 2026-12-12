# Spectral weights and shifted regional response

Baseline: CNNA 3.0165 (`cfe1c59b4d7fe35350e7c99132075dc53cf6625ced2b35a83291cadc1a8b520c`). The two useful ideas are **state-resolved spectral weight** and a **spectral-parameter-dependent regional response**. This work does not substitute the primitive graph Laplacian for the actual Response coupling, nor does it introduce lengths, inertia, physical time, or a mass constant into CNNA.

## Native Lean

All proofs are on the existing named Omega Response and its scalar foundation where applicable.

1. For a regional sector projector P, if U and V are the needed left/right inverses of A+sI and K+sI respectively, the exact regional identity is

       PUP-PVP = PU(K-A)VP.

   No invertibility of the full analytically constructed global operator is asserted in Lean. On the named carrier the proof uses a difference-preserving U and cancels the shared shift before applying the inverse hypotheses.
2. The actual sector commutator C gives the positive paired operator -C^2, and the R249 unit evaluation is its eigenmode with g=lambda(1-lambda). For any positive rational s a native shifted equation is solved exactly on this mode. The regional readout is s/(g+s). The binary-ternary case is identified with the very first actual flag-commutator term, not an illustrative graph matrix. In that case g=7/64; at s=1/8 the exact rational prediction is 8/15. This is a test of one summand, not a purported answer for the full all-grade sum.
3. For any finite normalized list of nonnegative spectral weights, partitioned into rates at most s and rates at least s, Lean certifies w<=2r<=1+w, where w is the weight of the lower list and r is the weighted mean of s/(g+s). The cut bin at equality can be assigned consistently to either list, with no double count. This is a constructive finite analogue of the spectral-projection inequality; it does not assert a spectral theorem in CNNA.
4. A separate two-spring comparison over the native rationals certifies the distinction between static and shifted elimination. With unit spring constants, boundary values (1,0) and interior mass m, the eliminated coordinate solves (2+s m)y=1 and the left reaction is 1-y. It is independent of m at s=0 and distinguishes any two unequal nonnegative m at s>0. This witness demonstrates non-identifiability from static data alone; it assigns no mass to Omega.

## Analytical bridge for the full operator

Let L be the full bounded positive all-grade, all-arity flag operator of 3.0165 on the compatible Response Hilbert realization, with kernel zero. For an actual sector projection P and s>0 define

    M_s(P)=s P(L+s I)^(-1)P.

For a unit x in ran P its quadratic read m_s is the integral of s/(lambda+s) against its state-resolved spectral measure. Pointwise bounding this scalar filter by 1/2 on the two sides of s yields

    max(0,2m_s-1) <= mu_x([0,s]) <= min(1,2m_s).

The continuous regularization is appropriate because norm convergence of an operator need not give uniform convergence of sharp spectral projections at a band edge. As s decreases to zero the read tends to zero for each fixed x (there is no zero atom). Convergence is uniform on every fixed finite-dimensional package, by strong convergence of the contractions and finite dimensionality, but not uniform over all unit x: for the previously constructed high-label contrasts x_a,

    1-<x_a,M_s(I)x_a> <= <x_a,Lx_a>/s <= 27/((a-1)s).

Thus at any fixed positive s their normalized response tends to one as a grows. The two limits genuinely differ. This is not experimental noise or a mass on the zero eigenvalue. No uniform conclusion has been inferred for infinite-dimensional regional projections.

Let delta_N=||L-L_N|| for the genuine arity truncation, with 0<=L_N<=L. Inverse order between L_N+sI, L+sI, and L_N+(s+delta_N)I yields

    0 <= M_s^(N)(P)-M_s(P),
    ||M_s^(N)(P)-M_s(P)|| <= delta_N/(s+delta_N).

The bound follows by subtracting the resolvents of L_N+sI and L_N+(s+delta_N)I and maximizing the scalar difference on lambda>=0. Inverse order itself follows by writing <x,B^(-1)x> as sup_y (2 Re<x,y>-<y,By>) for B>=sI. Using the analytic 3.0165 bound delta_N<=1332/(N-1) keeps the certificate uniform over all states and all anchors. Combining it with the band inequalities gives two computable bounds on the global band's weight from the regularized arity-truncated read. This statement concerns arity, not a finite choice of longitudinal cuts.

## Regional elimination before or after regularization

For Q=I-P, write L_PP, L_PQ, etc., with restrictions to the corresponding closed subspaces. On ran P,

    P(L+s I)^(-1)P =
      (L_PP+s I_P - L_PQ(L_QQ+s I_Q)^(-1)L_QP)^(-1).

Proof: solve the Q-block equation for the exterior component and substitute it in the P-block equation. The subtracted operator is positive and zero exactly when L_QP=0, since (L_QQ+sI_Q)^(-1) is strictly positive bounded below for bounded L. Consequently inverting the already-compressed operator misses the exterior feedback unless P reduces L. This is the precise test to apply to the existing regional projectors, not a prescription of a spectral geometry. No particular nonzero feedback coefficient for the full L is claimed yet; nor have the global Hilbert limits been ported into Lean.

The scalar reference checks and isolated Lean profile log distinguish exact finite arithmetic, native statements, and analytical global estimates. No full-project integration or build is claimed.
