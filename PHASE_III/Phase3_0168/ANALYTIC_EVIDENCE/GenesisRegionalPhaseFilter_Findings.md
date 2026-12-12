# A fixed binary cut can read an initially hidden phase

Baseline: CNNA 3.0167, archive SHA-256 `ee180158f8a46f2f22a469a1c5e1fcf1d410b69ffa563ccd334f6be9e6228e4b`. This continuation uses the **specified binary sector** and the full mixed-arity coefficient from 3.0167, not the earlier disjunction over ten cuts. No detector events, state reset, stochastic dynamics, clock, spacetime, or physical mass are assumed.

## 1. Fixed preparations on the same Response carrier

At a spine node u, use the actual binary projection P=P_2(u), the unit binary R249 evaluation x=eta_(2,u,0), and the actual ternary contrast y=eta_(3,u,0)-eta_(3,u,1). Write z=(I-P)y. The analytic full-tail calculation of 3.0167 gives Py=(3/2)x and ||z||²=3/4. The two preparations

    psi_+ = x/2 + z,   psi_- = x/2 - z

are therefore normalized without adjoining a square root. They have the same regional vector x/2 and equal exterior weight 3/4. More strongly, their values agree on every block-diagonal bounded observable relative to P and I-P; only the sign of the intervening coherence differs. They need not be orthogonal: their inner product is -1/2. Neither state is assumed to be a particle or a detector event. Native Lean verifies equality of the initial region directly with the actual projector and residual z=(I-P)y. The numerical squared norm of this particular exterior residual uses the analytical gradient comparison.

## 2. Positive filtered readout without inverses

Let L be the full bounded all-grade flag operator, 0<=L<=144 I on the compatible Response Hilbert realization. Set

    T_t = I-tL,      F_t = T_t P T_t.

For 0<t<=1/288 both T_t and T_(2t) are positive contractions. Thus F_t and I-F_(2t) are positive contractions. The effect

    E_t = (4 F_t + I-F_(2t))/5

is also a positive contraction. This convex combination is an operator identity; it is not an imposed random preparation or an event law. The filters are polynomial expressions in the actual L and this fixed P. They are not asserted to be primitive reflection words or a natural time evolution.

Let b=<z,Lx> and c=<PLx,PLz>. The difference of regional filtered squared energies is exactly

    D(t) = <psi_+,F_t psi_+> - <psi_-,F_t psi_->
         = -2 t b + 2 t² c.

The coefficient c need not be known. The two-scale combination cancels it:

    <psi_+,E_t psi_+>-<psi_-,E_t psi_-> = (4D(t)-D(2t))/5 = -4 t b/5.

The native theorem gives the general exact polynomial identity for any difference/addition-preserving K and actual P with visible and exterior parts; setting the visible component to x/2 gives the formula above. It does not construct the full L as a native endomorphism.

By the 3.0167 full operator calculation, b=-7/32+(sum_(q>=4) Gamma_q²)/36, Gamma_q=1/[(q-2)(q-1)]. In particular b<=-187/864. Choosing t=1/288 yields on the same fixed preparations

    <psi_+,E_t psi_+>-<psi_-,E_t psi_-> >= 187/311040 > 0.

The exact geometric reduction and scalar arithmetic are distinguished: the full b proof is analytical in the compatible realization, not a result inferred from the native algebra alone. The read is labelled regional because its readout uses P, but E_t itself is not supported on ran P alone. It uses global coupling both before and after the projection in the effect expression. An observer restricted to pre-filter regional data could not distinguish the two preparations.

## 3. Relation to the earlier resolvent test and numerical cutoff

For the normalized resolvent M_s=s(L+sI)^(-1), set W=M_s-I. Then ||W||<=144/s and ||W+L/s||<=144²/s². On the same explicit x,z, using Px=x, Pz=0,

    |<P M_s x,P M_s z> + b/s| <= 2*144²||z||/s².

Consequently even the single positive filtered effect M_s P M_s distinguishes these same preparations for s>=20*144², with contrast at least 1/(5s). The two-polynomial test avoids an inverse and gives an exact dependence on b at a much less extreme parameter.

If L_N is the true arity truncation, the same polynomial cancellation holds and

    |contrast(L_N)-contrast(L)| <= (4t/5) ||z|| ||L_N-L||.

Phase 3.0167's analytical arity remainder controls this while all longitudinal cuts stay present. Finite arity does not replace a finite spatial window. This computation does not prove a primitive implementation of the effect.

## 4. Verification

The native proofs concern initial darkness and equality of the actual binary cut, positive paired read for contractive filters, exact phase-dependent squared-energy identity, polynomial coefficients, and exact cancellation. The positivity and explicit numerical contrast for the full L use the compatible Hilbert realization and the earlier full-operator estimates. The arithmetic checker verifies the conservative fractions and the cancellation on exact rational samples. This is detached Lean kernel evidence; no full-project build or integration is claimed.
