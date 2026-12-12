# The zero-shift test for the binary exterior self-energy

Baseline: CNNA 3.0167, archive SHA-256 `ee180158f8a46f2f22a469a1c5e1fcf1d410b69ffa563ccd334f6be9e6228e4b`. All infinite assertions concern the compatible global Response Hilbert/gradient realization of that phase. Lean uses the named native Response directly for the finite exterior equations. A positive shift is a spectral regularization, not a physical time or an inertial parameter.

## 1. Which spectrum enters the self-energy?

Take the actual binary P=P_2(u) at a spine node, Q=I-P, A=PLP on ran P, D=QLQ on ran Q, and B=QLP. Thus

    Sigma(s) = B* (D+sI_Q)^(-1) B.

The outer operator D itself is gapless and injective. For the latter, if Dv=0 with v in ran Q then <v,Lv>=0, so v=0 by positivity and the proved global zero kernel. For gaplessness, the actual high-arity contrasts of arity a>=4 at u have their gradients in the two first branches with labels a-2,a-1. These supports are disjoint from the binary cone of P, so these unit vectors are in ran Q. They still satisfy <v,Dv>=<v,Lv><=27/(a-1). This shows that zero is in the exterior spectrum, without a zero vector eigenmode. It does NOT show that Bx excites that spectral edge.

For x in ran P put f=Bx and mu_x(J)=<f,E_D(J)f>. This is the exterior spectral measure **weighted by actual entrance into the exterior**. Write sigma_x(s)=<x,Sigma(s)x>. Then for s>0,

    sigma_x(s) = integral (lambda+s)^(-1) d mu_x(lambda).

Let c_2>0 denote the regional coercivity constant of 3.0166/3.0167. The Schur expression satisfies A-Sigma(s)>=(c_2) I_P by infimizing the full shifted form over the exterior with regional x fixed; its shifted version is >=(c_2+s)I_P. Hence Sigma(s) has a bounded monotone strong limit Sigma_0 as s decreases to zero, with 0<=Sigma_0<=A-c_2 I_P. No inverse of D at zero on all of ran Q is assumed. The same assertion with c_2=0 is true for any nonnegative arity-truncated L_N. In particular

    integral lambda^(-1) d mu_x(lambda) = <x,Sigma_0 x> < infinity.

The actual binarity coefficient in 3.0167 already gives ||B x||²>=34969/559872 for its unit binary evaluation x. Thus the response is not flat: since D<=144 I on ran Q,

    sigma_x(0)-sigma_x(s) >= (34969/559872) s/[144(144+s)].

This lower bound does not imply a finite slope.

## 2. Bounded static limit does not settle the slope

Put nu_x=d mu_x/lambda on (0,infinity), a finite measure. The exact difference reads

    sigma_x(0)-sigma_x(s) = integral s/(lambda+s) d nu_x(lambda).

In particular, for any r>0,

    (1/2) nu_x((0,s]) <= sigma_x(0)-sigma_x(s)
        <= nu_x((0,r]) + (s/r) nu_x((0,infinity)).

This identifies the weighted low band to measure. For the right slope, monotone convergence gives the sharp alternative

    lim_(s down to 0) [sigma_x(0)-sigma_x(s)]/s
       = integral lambda^(-2) d mu_x(lambda)
       = lim_(s down to 0) ||(D+sI_Q)^(-1) f||².

Thus the slope is finite exactly when f is in ran D, equivalently when the unshifted exterior equation Dv=f has a finite-energy solution. Otherwise the static value is finite but the right slope has infinite magnitude. This exact condition has **not** been classified for the specified binary x of CNNA.

More generally, for integer k>=1 the alternating derivative at positive s is k! times integral (lambda+s)^(-k-1) d mu_x. A real analytic extension through zero for this scalar read holds if and only if mu_x is supported a positive distance from zero (including the zero-measure case). A gap gives a convergent geometric expansion. Conversely all Taylor coefficients of such an extension must agree with the corresponding monotone limits of the inverse moments. Any nonzero mass below a lambda smaller than the radius of analyticity then forces coefficients growing at least as lambda^(-k), contradicting that radius. This is a gap for the *seen* measure only.

The strong operator limit need not be norm convergence. Put C=D^(-1/2) B (defined via the finite first inverse moment; it is bounded with C*C=Sigma_0). The exact operator formula is

    Sigma_0-Sigma(s)=C* s(D+sI_Q)^(-1) C.

It converges in norm if and only if ||E_D((0,r]) C|| tends to zero as r decreases to zero, by the previous two-sided band comparison in operator order. No such assertion is made for all states in the binary cone.

## 3. A precise link to a local inverse spectral moment, not a global trace

For 0<alpha<1, by nonnegativity and the substitution s=lambda u,

    integral_0^infty s^(-1-alpha) [sigma_x(0)-sigma_x(s)] ds
      = c_alpha integral lambda^(-1-alpha) d mu_x(lambda),
    c_alpha = integral_0^infty u^(-alpha)/(1+u) du.

The integrals can be infinite. The constant is positive and finite by the two endpoint exponents. This is a local Mellin test for the strength of the exterior soft contribution. It does not identify a trace zeta function with this state-dependent quantity. The dyadic bins (2^(-j-1),2^(-j)] yield direct positivity certificates: the slope is finite exactly when the sum of 2^(2j) times the mu_x weight of these bins is finite, because the exact inverse-square weighting differs by at most a factor four. Bins away from zero are harmless.

## 4. A constructive positive-shift test with error control

Write y_s=(D+sI_Q)^(-1) f. On the named carrier Lean proves the two-shift identity directly from the exterior equations, with no premise of a global inverse:

    sigma_x(s)-sigma_x(t) = (t-s) <y_s,y_t>.

For approximate solutions it gives the exact correction <y_s,r_t>-<r_s,y_t>, with r_s=f-(D+sI_Q)y_s. The native residual iteration maintains K y_n+r_n=f exactly, for additive K with K0=0. Analytically choose K=(D+sI_Q)/(M+s), f replaced by f/(M+s), M=144; the nil start is zero. Then y_n is a finite polynomial in D applied to f and its norm error is at most (||f||/s)(M/(M+s))^n. This is a comparison calculation, not primitive Response dynamics.

With arity truncation let delta_N=||L-L_N|| and replace f,D by f_N,D_N. For a finite computed y, the full residual is at most

    ||r_N|| + delta_N (||x||+||y||);

dividing by s bounds ||y-y_s||. Thus an enclosure for ||y_s||² can be computed without subtracting nearly equal self-energies. For example, if the norm error is e, the absolute squared-norm error is <=2||y||e+e². Certifying an actual near-zero rate requires carrying out this computation or further spectral estimates; the code does not contain a full native L_N action.

There is also a sharper uniform arity error bound on Sigma itself than the crude two-resolvent estimate. Positivity gives ||D^(-1/2) B||<=sqrt(M), and likewise for the truncation. Thus ||(D+sI_Q)^(-1)B||<=sqrt(M)/(2 sqrt(s)), by maximizing sqrt(lambda)/(lambda+s), and likewise for N. Subtract the two sandwich formulas, telescope the entrance/exit factors, and use the resolvent identity for the middle difference. This proves

    ||Sigma(s)-Sigma_N(s)|| <= delta_N [sqrt(M/s)+M/(4s)].

The factor 1/s here uses the actual positive block structure; blindly bounding two independent inverses would give 1/s². The arity remainder of 3.0167 gives delta_N<=832/(N-1) analytically with the spatial carrier unchanged. The estimate does not by itself control the zero shift.

## 5. Why neither behavior can be inferred from the current three properties

A comparison, not a CNNA substitute: choose P=R, D diagonal on an exterior sequence with d_n=16^(-n), n>=1, and optionally an additional eigenvalue 1. Take A=2. For the singular case set B1=(8^(-n)) on the sequence and zero on the additional mode, so Sigma_0=sum 4^(-n)=1/3. At s_n=d_n, the tail starting at n gives

    sigma(0)-sigma(s_n) >= (1/2) 4^(-n) = (1/2) sqrt(s_n).

The slope diverges; no zero atom occurs. For the regular case instead let B couple only to the eigenvalue 1 with squared amplitude 1/3. The same D, A and Sigma_0 now give sigma(s)=1/[3(1+s)], analytic through zero. Both block operators are positive, injective, globally gapless with regional coercivity and nonzero feedback. Positive semidefiniteness follows by completing the square with C=D^(-1/2)B; the Schur constant A-||C||² is 5/3. In the regular example gaplessness is exterior and invisible; in the singular example gaplessness is sampled by the entrance. The two examples show exactly why the present CNNA hypotheses alone cannot select a finite or infinite slope.

Kernel evidence in `GenesisExteriorSelfEnergy.lean`: actual complementary projection darkness, exterior symmetry and positivity, ingress/egress adjoint pairing, exact two-shift and residual identities, and exact finite iteration. The exterior spectrum, limiting criteria, Mellin relation, and norm-error estimates are analytical. The finite rational checker verifies comparison samples and constants. No full-project build or integration is claimed.
