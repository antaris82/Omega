# Phase 3.0168 — Binary self-energy: scalar reduction and certified moments

## Evidence boundary

The unmodified 3.0167 host delivery passed integration of 18 indexed targets and isolated checking of 10 targets (only propext and Quot.sound, no warnings). The original host review is retained, including the distinction between an analytic coefficient in the compatible model and an independently derived kernel identity. The two submitted phase-filter bundles are byte-identical; retain one copy. Their 11 isolated profiles are recorded as external evidence. The reported separate ten self-energy statements were not attached: the second upload repeats the phase-filter files. Three new, unelaborated named-carrier secant/Ritz identities are supplied instead, not represented as the missing reviewed source. The duplicate ff_feedback_simplex_offdiag / ff_cross_eta_distinct_pair remains in the source and is marked in the registry; no silent change of a reviewed source.

All infinite assertions below refer to the SAME compatible isometric real Response gradient realization, with R248/R249 radial identities, full Haar block decompositions, unique parent edges and bijective longitudinal transport. For the symmetry reduction additionally require that the label-preserving subtree permutations act on this realization as isometries permuting the actual flags (this follows analytically by their gradient action and the selected-cone Haar spans). This bridge is not a native Lean theorem. The flag starts at physical arity 2 and is label-ordered by construction, not an emergent physical selection. No physical time, frequency, inertia, mass, phase-collapse or event law is assigned. The full L is the actual unweighted all-grade flag operator. The variable s is a positive spectral regularization parameter.

## 1. Scalar self-energy from the intrinsic flag symmetries

Fix a spine node u, P=P_2(u), Q=I-P, x=eta_(2,u,0) of norm one, y=eta_(3,u,0)-eta_(3,u,1), z=y-(3/2)x. Their full profiles give Py=(3/2)x, Pz=0, ||z||^2=3/4. The last two numerical identities remain analytic; no new native certificate of Py has been completed.

At every strict selected binary descendant w of u, exchange its first two child subtrees, preserving the remaining labels and the labels inside each exchanged subtree. Since each physical arity contains both first labels, every sector flag and edge incidence is mapped to the corresponding flag/incidence. The compatible gradient isometry preserves the represented H (the full union of local Haar blocks is mapped onto itself) and Q(L) by nonnegative bijective reindexing. It preserves P, fixes x and z, and reverses the sign of the binary root Haar mode at w. Hence any image of x or z under a bounded operator commuting with these isometries is orthogonal to every strict-descendant binary Haar mode. Since the binary Haar decomposition of ran P is total, P L x=a x, P L z=b x; the same holds for L_N, and P(L+sI)^(-1)x=g(s)x. Here a=<x,Lx>, b=<z,Lx>.

Put D=Q L Q on ran Q and f=Q L x. Write sigma(s)=<f,(D+sI)^(-1)f>, y_s=(D+sI)^(-1)f, and g(s)=<x,(L+sI)^(-1)x>. The full shifted solution splits as g(s)(x-y_s): the exterior block equation and the one-dimensional regional fixed subspace give

    sigma(s)=a+s-1/g(s),
    ||y_s||^2 = <x,(L+sI)^(-2)x>/g(s)^2 - 1 = -sigma'(s).

Coercivity L>=c_2 P, c_2=7/16, gives g(s)<=1/(c_2+s), by applying inverse order only AFTER adding sI. Also g(s)>=1/(M+s)>0. Thus g(0+) exists finite and positive. The spectral theorem now gives: the exterior solution norm stays bounded iff the inverse second local spectral moment of x for the FULL L is finite, equivalently x lies in ran L (ker L=0). Equivalently f lies in ran D, from the analogous exterior spectral theorem. In that case y_s converges strongly to the unique finite-energy static exterior solution. Otherwise ||y_s||^2 increases to infinity although sigma(0+) is finite. No decision between these alternatives is implied by global gaplessness.

The exterior D itself is injective and gapless: positive L with zero kernel gives injectivity of the compression, and high-label Haar contrasts based at u outside the first two labels lie in ran Q and have Q(x_a)<=27/(a-1). The latter uses the actual high-label witnesses, not a generic nonzero compression. All statements are analytical. The same scalar reduction is valid for L_N for positive s; no claim that L_N is injective.

## 2. A stronger global arity certificate: 70

Use the existing ambient oriented edge space and the p-child synthesis S_p, H_p=S_p/p, G_p=(I-H_p)^(-1), a_p=(p-1)/p. Let C_p center the first p child coordinates at each parent, C_1=0, B_p=C_p-C_(p-1). The weighted readouts F_p(c)=a_p eta_(p,u,c) (zero for c>=p) are the columns of M_p=a_p G_p C_p; M_1=0. Distinct p-Haar blocks at different anchors are orthogonal: selected ancestor/descendant blocks pair to zero by balance, all other blocks have disjoint gradients. The exact local simplex frame gives ||M_p||^2=a_p<=1, since its column Gram is a_p times C_p. This uses all anchors, not a fixed cut. At the same anchor, the mixed arm Gram is p/(p-1) when p is the larger arity. Centered coefficients therefore give <F_p(c),F_r(c)>=||F_r(c)||^2 for p>=r (including zero cases). Thus the increments of each individual edge are pairwise orthogonal and their squared norms telescope.

For arbitrary finite joint input families, split M_p-M_(p-1) into a_p G_p B_p and R_p=(a_p G_p-a_(p-1)G_(p-1))C_(p-1). The exact unique-parent count (S_p^n)^* S_r^n=min(p,r)^n I implies orthogonality of S_p^n B_p across p at equal n. Thus the first joint synthesis norm is at most sum_(n>=0) sup_p a_p p^(-n/2). At n=0 use 1; at n=1 use 7/18 since 4p^3-27(p-1)^2=(p-3)^2(4p-3)>=0; for n>=2, (p-1)/p^2<=1/4 and p>=2 give (1/2)2^(-n/2). Summing n>=2 gives 1/[4(1-1/sqrt(2))]<=6/7 by 1/sqrt(2)<=17/24. Hence the first norm is <=9/4.

For p>=3, ||G_p||<=12/5 (1/sqrt(3)<=7/12), ||H_p-H_(p-1)||=1/sqrt(p(p-1)), and the resolvent identity gives

    R_p=(a_p-a_(p-1))G_p C_(p-1)+G_p(H_p-H_(p-1))M_(p-1).

Using ||M_(p-1)||<=1 and 1/sqrt(6)<=5/12, ||R_p||<= (17/5)/sqrt(p(p-1)). R_2=0. The squared sum of the latter bounds is (17/5)^2/2; its joint synthesis norm <=17/7 since 1/sqrt(2)<=5/7. Thus the combined Bessel constant for all increments is (9/4+17/7)^2<=22.

At fixed child arity q>=3, Gamma_q=1/[(q-2)(q-1)], rho_q=R_(q-1)(v)-R_q(v). Dot's exact radial Gram gives Bessel norm <=(3+2 sqrt(2)) Gamma_q <=6 Gamma_q on all anchors. The actual commutator is f wedge rho_q with f=F_p-F_(p-1) for p<q and f=-F_(q-1) for p=q; p>q is zero. At each child v the sum over p of ||f||^2 is exactly 2||F_(q-1)||^2<=2. The Bessel bound on f over all p and v is <=22+1 (the diagonal uses M_(q-1)). Apply ||(f wedge rho)x||^2 <=2(||f||^2|<rho,x>|^2+Gamma_q|<f,x>|^2). Hence

    ||L^[q]|| <= 2(2*6+22+1) Gamma_q = 70 Gamma_q,
    0<=L<=70 I,   0<=L-L_N<=70/(N-1) I.

This also proves boundedness directly from arity exhaustion without a separate longitudinal layer argument. The exact previous lower tail 7/[32(N-1)] remains applicable. The argument relies on the stated compatible realization. CHECK_TAIL70.py tests rational constants and actual mixed Gram coefficient arithmetic; it is not an independent kernel proof of the infinite representation.

## 3. Independently expanded first-moment rows and certified full moments

For the actual x,y,z the past grade terms vanish: when any ancestor radial atom reaches u, its selected arity includes both first labels; each of the two opposite coefficients is multiplied by the same arm factor. Off-path pairings vanish. Thus every wedge coefficient on x and y is zero before u. For grades d>=1, the radial amplitudes at each selected descendant are t_i a^(-(d-1)) where t_i are the initial balanced arm coefficients. Summing all grade pairings for binary/binary, binary/ternary, ternary/ternary gives factors 1, 3/2, 3 respectively when using the local radial inputs R_2 and R_3 instead of the initial contrasts.

CHECK_SELF_ENERGY.py independently expands the four root/radial input coefficient patterns, rather than importing CHECK_SYMBOLIC_ROWS.py. The row formulas follow by applying the actual wedge energy polarization to these arm coefficients. It additionally applies the actual full-tail commutator vectors and pairs the results using the archived R249 atom Gram for q=3..8. This is a new row derivation within the same analytic gradient model, not an independent construction of the global Hilbert realization.

Write G=Gamma_q, a_q=<x,L^[q]x>, b_q=<z,L^[q]x>, d_q=<z,L^[q]z>. For q=3, (a_q,b_q,d_q)=(1/2,-3/32,9/32). For q>=4, after summing all grades and child labels the parent rows are:

| Parent | a row | b row | d row |
|---|---|---|---|
| 2 | G/2 | -G^2/16 | 5G^2/48 |
| 3 | G(7G+9)/54 | G(13G-36)/144 | G(72-13G)/144 |
| 4<=p<q | H_p | 0 | 3H_p/4 |
| p=q | J_q | 0 | 3J_q/4 |

where

    H_p=G(10G+1)/(p(p-1)) -7G^2/(p-1)^2 +2G^2/(p-1)^3 -G^2/p^2 +2G^2/p^3,
    J_q=G (q-2)/(q-1) [1-G(q-2)(q-3)/(q-1)^2].

The paired-wedge formula, actual weighted Gram, and root/radial coefficients are the same mathematical primitives as 0167, but the new symbolic implementation derives all three entries together. The sign of b_q is negative for every q, so b<0 follows already from b_3 without evaluating zeta. The closed form in 0167 is reproduced. From G<=1/6 and H_p<=G(10G+1)/(p(p-1)), J_q<=G, obtain 0<=a_q<=3G, 0<=d_q<=2G, |b_q|<=G/4 (for q>=4). All tails are therefore rationally certified. At N=256 the exact summed moments, with outward rounded enclosures for the FULL operator, are

    1.280552 <= a <= 1.292318,
    0.216662 <= |b| <= 0.217643,
    0.863342 <= d <= 0.871186.

The previous sharper rational b certificate remains valid. The interval display rounds outward; the underlying arithmetic uses fractions. All grades are included by geometric summation.

## 4. Exact second moment with all longitudinal grades retained

A finite arity cap N does NOT require truncating the longitudinal tree. For a root contrast h_a with arm coefficients t_i, let V_h be the local grade-zero action of L_N on h_a, and V_a the same local operator applied to the ambient radial input R_a. Both are finite rational combinations of incoming child edges and radial cones at those children. Generate them by actual C* C action: for K=f wedge rho, -K^2 h = f(Gamma <f,h>-<f,rho><rho,h>)+rho(||f||^2<rho,h>-<f,rho><f,h>). This uses the original flag increments and the full-tail Gram.

Let T_a=(1/a) sum of the first a child embeddings of the below-root gradient space. Its norm is 1/sqrt(a). Define W_a=sum_(k>=0) T_a^k V_a, convergent geometrically. Past darkness and the radial continuation of the input give the exact all-grade formula

    L_N h_a=V_h+sum_i t_i tau_i W_a.

Here tau_i is the child embedding of ambient gradient profiles, not an assertion of a new primitive Response operator. The mixed embedding identity (T_a^k)^*T_b^k=max(a,b)^(-k) I follows from the unique parent and count of common selected paths. For m=1/max(a,b), absolute summability and separating k=l,k<l,k>l yield

    <W_a,W_b>=[<V_a,V_b> + sum_(j>=1)<V_a,T_b^j V_b> + sum_(j>=1)<T_a^j V_a,V_b>]/(1-m).

If V has radial coefficient r_(i,p) at child i, then

    sum_(j>=1)<V,T_b^j W>=sum_(i<b,p) r_(i,p)<R_p,W> / [b(1-1/max(p,b))].

The incoming edges of V have no overlap at positive shifts. Each radial term reaches min(p,b)^(j-1) descendants and contributes p^(-(j-1)) times b^(-j), giving the formula. Similarly <R_p,W_b>=<R_p,V_b>/(1-1/max(p,b)). These geometric identities give all cross terms of the norm of L_N h_a exactly, without enumeration of arbitrarily many grades. CHECK_SECOND_MOMENT.py checks shifted overlaps directly against the archived atom Gram for N=3,4, depths 1..3 and a,b=2,3. For N=3 the exact exterior second moments (||Q L_N x||^2, <Q L_N x,Q L_N z>, ||Q L_N z||^2) are (11/256,-21/256,45/256); for N=4 they are (444319/7558272,-1281521/10077696,754961/2239488). At N=64 they are approximately (0.1130964971,-0.2881068251,1.0388458048), computed as fractions. Projection onto P uses the symmetry result of section 1; only its scalar component along x survives. These are moments of the all-grade finite-arity operator, not of a finite-tree surrogate or the full L.

## 5. Residual certificate for the actual exterior problem

Use D_N=Q L_N Q and f_N=Q L_N x. For an exterior trial v=alpha z with rational alpha, set r_N=f_N-(D_N+s)v. The exact second moments give

    ||r_N||^2=||f_N||^2-2 alpha(<f_N,D_N z>+s b_N)+alpha^2(||D_N z||^2+2s d_N+s^2||z||^2).

Because 0<=L^[q]<=70 Gamma_q and the individual source energy rows are bounded above by 3 Gamma_q,2 Gamma_q, summing norms of each q term gives

    ||(L-L_N)x|| <= 15/(N-1), ||(L-L_N)z|| <=12/(N-1).

Thus epsilon=||r_N||+(15+12|alpha|)/(N-1) bounds the actual exterior residual ||f-(D+s)v||. It follows that ||y_s-v||<=epsilon/s. The variational identity for J_s(v)=2<f,v>-<v,(D+s)v> gives

    sigma(s)-J_s(v)=<y_s-v,(D+s)(y_s-v)> in [0,epsilon^2/s].

Use the dual test |b|<=||(D+s)z|| ||y_s||, with ||(D+s)z|| <= sqrt(||D_N z||^2+2s d_N+s^2||z||^2)+12/(N-1). Independently, sigma(0+)<=a-c_2 and lambda/(lambda+s)^2<=1/(4s) give ||y_s||^2<= (a-c_2)/(4s). The upper bound ||f||/s may also be used. No inverse at s=0 is assumed. The finite Ritz trial is alpha=b_N/(d_N+s||z||^2). CHECK_SECOND_MOMENT.py uses rational outward square-root enclosures and prints intervals for the actual scalar sigma(s) and exterior solution norm at several positive s (N=64). The intervals widen at small s. They do NOT decide whether the limiting slope is finite. Resolving this will require a larger exterior trial space and a residual/tail estimate that remains effective as s decreases, or a proof of the actual low-spectral-weight decay. The original 10 Dot secant statements were not supplied; the three new native candidates prove the abstract residual secant and Ritz algebra, not the global convergence or numerical moment estimates.

The scalar symmetry reduction also permits the equivalent computation of the two full-L inverse moments, with no explicit construction of D. The 1/s residual amplification is real; it must not be hidden by choosing only a large shift. A certificate of a uniformly bounded family of approximate static exterior solutions with residuals tending to zero suffices classically (weak compactness and closedness); a constructive limit requires an actual Cauchy modulus or a named representative.

## 6. Countermodels: static and finite positive moments do not settle the slope

The following are comparison operators, NOT Omega. Keep the two-mode data a,b,d, with n=||z||^2=3/4, set the exterior e=z/sqrt(n) as a D-eigenvector with rate d/n and coupling b/sqrt(n), and add an orthogonal soft diagonal family lambda_j=2^-j, j>=1. Choose kappa>0 with b^2/d+kappa<a-c_2; the certified intervals allow kappa=1/4. Add two more exterior rates 1/7 and 1/2 to BOTH models. In the first model give the soft diagonal family f-weight kappa lambda_j^2, with no additional weights on the two extra modes. Its extra static moment is kappa, its extra squared coupling norm kappa/3, and its extra <f,D f> moment kappa/7; its extra inverse-second moment diverges (kappa per j). In the second model give weights kappa*(7/15)*(1/7) and kappa*(8/15)*(1/2) to the two extra modes and zero to the soft family. The static and the same two positive moments agree exactly, by weighted means of rates 1/3 and 1/7 for rate and rate squared. The extra inverse-second moment is 13 kappa/3, finite. Both block matrices are bounded, positive, injective, gapless, and satisfy L>=c_2 P by square completion with D^(1/2); both have the same a,b,d and static sigma. This illustrates why global gaplessness, nonzero b, positive regional coercivity and even finite spectral moments do not settle the regularity of the specific Omega channel. It does not purport to match every actual higher moment or the complete Omega geometry.

## 7. A simpler phase-sensitive effect, without claiming regional implementation

Dot's two-filter convex effect and its contrast remain valid. With the new bound M=70, one may take t=1/(2M) and obtain the larger lower contrast 187/151200. There is also a different global algebraic effect. For R=2P-I, K=(L-RLR)/2=P L Q+Q L P satisfies -M I/2<=K<=M I/2. Therefore E=(I-L/M+RLR/M)/2=I/2-K/M is a positive contraction. For psi_+ = x/2+z and psi_- = x/2-z, the effect contrast is -2b/M>=187/30240. It is an average of two GLOBAL energy effects, one conjugated by the actual primitive sector reflection; unlike Dot's filter it need not end in a regional P read. No autonomous implementation, event rule, or physical probability interpretation is claimed. Regional block-diagonal observations remain insensitive to the initial relative sign.

## 8. Formal status and remaining proof obligations

11 externally audited Dot phase-filter statements, byte-identical; three new unelaborated candidates in GenesisSelfEnergyCertificate. No local Lean executable. No independent full model of the radial realization. The static and second-moment estimates are analytic plus exact arithmetic evidence. Open: actual native P_2 y=(3/2)x and ||z||^2=3/4 certificates; symmetry bridge and full gradient realization; actual small-s slope (finite versus divergent) and any singular exponent; effective many-mode exterior residual certificate; global rank-four anchor classification; native 16 escape-probe pairings; right-cone induction; full flag normalizer. No claim of spontaneous symmetry breaking, inertia, or physical mass.
