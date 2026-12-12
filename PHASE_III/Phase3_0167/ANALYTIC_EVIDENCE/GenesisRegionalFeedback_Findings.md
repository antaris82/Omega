# The full Omega coupling has regional feedback

Baseline: CNNA 3.0165, SHA-256 `cfe1c59b4d7fe35350e7c99132075dc53cf6625ced2b35a83291cadc1a8b520c`. On the compatible Response Hilbert realization, the **full** all-grade, all-arity flag operator L fails to reduce at least one of the ten actual sector projections listed below. A rational, strictly positive uniform lower bound for this finite disjunction is given. This is not a claim that one specified member has been individually identified, nor that feedback of one summand survives summation without proof.

## 1. Four actual line probes

Fix any spine anchor u and put a=513 (physical arity). Let x=eta_(2,u,0), y=eta_(a,u,0), f=eta_(a,u,a-2), g=eta_(a,u,a-1). These are the native unit R249 one-edge evaluations. Set z=(f-g)/||f-g|| and write q(v)=<Lv,v> for a unit vector v. The earlier binarity certificate and global high-label test give

    q(x)>=7/64,      q(z)<=27/(a-1).

The normalization z is exactly the previous high-label contrast: the centered coefficients cancel on all other children, leaving two opposite equal-amplitude full tails. The choices use the all-arity operator L; no arity truncation is involved in this comparison.

The same-arity R249 simplex pairings are <y,f>=<f,g>=-1/(a-1). The mixed pairing is <x,y>=a/(2(a-1))>=1/2. For the latter, use the actual first-edge gradient coefficients delta_(c,i)-1/p of eta_(p,u,c) and their selected radial continuations. Only the two binary branches contribute. Their common arm inner product is 1+1/(a-1), from the edge and the mixed full-tail radial Gram. The coefficient dot product on those two branches is (1/2)(1-1/a)+(-1/2)(-1/a)=1/2. This mixed-pair gradient calculation is analytical, not a native Lean theorem.

## 2. Simultaneous disjunction and an explicit positive bound

For a unit v let E_v=|v><v| and r_v=Lv-q(v)v. Let e=max_(v=x,y,f,g)||r_v||. For unit v,w with nonzero overlap, self-adjointness gives

    (q(w)-q(v))<v,w> = <r_v,w>-<v,r_w>,

so the energy difference is at most 2e/|<v,w>|. The norm of r_v is ||[L,E_v]||, by the off-diagonal block decomposition of a self-adjoint operator.

In particular |q(x)-q(y)|<=4e and |q(y)-q(f)|, |q(f)-q(g)|<=2(a-1)e. With alpha=<f,g> and r=<r_f,g>, the normalized two-label contrast gives

    q(z)-q(f) = (q(g)-q(f)-2r)/(2(1-alpha)).

Hence |q(z)-q(f)|<=(a-1)e, and |q(x)-q(z)|<=(3a+1)e. The strictly separated actual diagonal energies therefore imply e>=29/(512*1540).

For each R249 probe eta_(p,u,c) the actual projector sandwich recovers the line:

    lambda_p E_eta = P_p(u) P_(p+1)(uc) P_p(u) - P_p(uc),
    lambda_p = (p-1)/p^3.

Lean verifies this algebraic reconstruction on the named carrier; the identity passes to the compatible Hilbert realization by density of the named carrier and boundedness of these finite expressions. It does not require the global L itself to map named points to named points. Apply the commutator Leibniz rule in that realization. The three cuts for each probe form the finite union

    P_2(u), P_2(u0), P_3(u0);
    P_a(u);
    P_a(u0), P_(a+1)(u0);
    P_a(u(a-2)), P_(a+1)(u(a-2));
    P_a(u(a-1)), P_(a+1)(u(a-1)).

Let d be the largest ||[L,P]|| over this list. The sandwich gives ||[L,E_eta]||<=4d/lambda_p. Since p is either 2 or a, the smaller lambda is 512/513^3. Rearranging gives

    d >= beta = 29/(6160*513^3) > 0.

The bound is conservative. Nevertheless it is for the full coupled L, with no transfer of a single-term commutator to a sum. The anchor may be chosen at any spine height, and the proof does not distinguish which of the ten cuts attains the largest defect.

## 3. Consequence for shifted regional readout

Choose a maximizing P from the finite list, Q=I-P, and let B=P L Q, so ||B||=||[L,P]||>=beta. On the regional subspaces write

    A=P L P + s I_P,  D=Q L Q + s I_Q,  S=A-B D^(-1) B*.

All inverses exist for s>0; L is bounded and nonnegative. For M=144, each of A,D,S has norm at most M+s, and S>=s I_P (e.g. minimize the full positive shifted quadratic over the exterior component). The true regional resolvent is S^(-1), not A^(-1). Indeed

    S^(-1)-A^(-1) = S^(-1) B D^(-1) B* A^(-1).
    
Multiplying by S and A and using D^(-1)>=(M+s)^(-1) I gives

    ||S^(-1)-A^(-1)|| >= beta^2/(M+s)^3.

Thus one and the same cut from the ten has strictly positive feedback at every positive shift, including when the overall spectral response is normalized by s (multiply the bound by s). No inference of physical inertia, time, mass, particles or events is made.

## 4. Verification separation

The isolated Lean module proves the actual scaled line reconstruction, commuting-line consequence, residual/energy identity, exact intra-arity simplex overlap and a qualitative four-line test on the native Response carrier. The quantitative disjunction uses the analytical Hilbert realization and existing global energy bounds; it is not kernel-verified as a spectral statement. The exact rational script checks the constants, radial pair entries and menu combinatorics. No full-project build or integration is claimed.
