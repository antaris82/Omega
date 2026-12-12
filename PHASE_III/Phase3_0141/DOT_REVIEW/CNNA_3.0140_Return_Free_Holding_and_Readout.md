# A fixed, return-free storage, emission and arity-readout circuit

Verified input: Phase 3.0140 PrimitiveHolding, SHA-256
`e419c664b88984dc42cd5c05dcc37a15c243fe3ddc8255d9053c875e463abf08`.
The construction below is analytic on the named global Response energy carrier. It uses the primitive spine gate reviewed in 3.0140 and a new four-ary converter. The latter is deliberately inside the senary partner of the holding gate; transplanting the earlier seven-ary converter to this site would not justify that containment.

## 1. The primitive holding step

Use the translated normalized binary spine Haar modes x_j on one global energy completion. Let U send x_j to x_(j+1). Let W be the actual five-reflection word at binary spine -1 with its senary partner at spine 1, and set c=4/5, d=3/5. In 3.0140 notation the rebased forward/reverse witnesses and spine holding step give
[
  UW x_0=c x_0+d x_1,qquad UW x_{-1}=-d x_0+c x_1 .
]
This choice of U is geometric, not an extra letter. The conversion below acts **after** U, at spine 1.

## 2. A converter entirely within arity four

Write Q for the four-ary sector at spine 1, and let Q_n^{(j)} be the sum of the actual four-ary cuts at every binary descendant of depth n below spine j. Thus Q_0^{(1)}=Q; at each j the fronts are disjoint internally and nested in n. Set y=x_1 and abbreviate Q_n=Q_n^{(1)}. For every binary spine cut B_a at a<=1,
[
 B_a Q_n y=lambda_n y,qquad
 lambda_n=2^{1-n}/3 quad (nge1).
]
Indeed the R249 compression for one terminal has coefficient C_4=1/6 and ancestor amplitude decay 2^{-(n-1)}. In the eta recursion, the two child evaluation terms cancel on taking their sum, so the sum of eta over each complete binary subfront equals its parent eta. At the two first children the common ancestor cancels against the opposite amplitude signs of y, leaving twice y. This uses `r249_ancestor_action`, `r249_eta_cons`, `r248CEnergy` and the existing rebase covariance, not an imposed quotient or local-star substitution. The same relation holds at translated anchors.

The orthogonal pieces of y in (Q_4,Q_3-Q_4,Q_2-Q_3,Q_1-Q_2,I-Q_1) have weights (1,1,2,4,16)/24. Put D_n=I-2Q_n. Define unit vectors a=D_4D_3D_2 y and b=D_3D_2D_1 y. Their overlap data are
[
  langle a,yangle=3/4,quad langle b,yangle=1/2,quad langle b,aangle=5/12.
]
Let R_a,R_b denote the rank-one reflections about these lines, realized by conjugating the existing three-letter binary shell reflection R_y by the indicated D's. Then T=R_b R_a and
[
  r_1:=Ty=y-	frac32a+	frac14b.
]
Its band coefficients are (9,-3,11,-3,-1)/4. Their weighted sum is zero, their weighted squared sum is one, and all are supported on Q. Thus every B_a annihilates r_1, and T fixes x_0 by the same shadow relation and orthogonality of x_0 and y. Each D_n has exactly the exhibited 2^n elementary factors (global signs cancel since the count is even). The shared D_3,D_2 cancel in the central product, leaving 14+3+18+3+28=66 factors for T, hence **71 exhibited primitive reflections per step** for L=T U W. This is not a minimality assertion.

## 3. A globally positive detector and a full invariant no-return space

The naive difference Q-B_1, with B_1 the binary cut at the same anchor, is not a sharp emission detector: it assigns 1/6 to the held mode x_0. Put v=Qx_0, so that ||v||^2=1/6. By `r249_Q_ancestor`, all the upstream binary ancestor modes x_k (k<=0) project into Q as scalar multiples of that same v; this is the same cut profile scaled by the ancestor coefficient. Descendant binary modes in B_1 are fixed; blocks in other branches are disjoint and annihilated. The binary Haar basis or the corresponding totality lemma gives, for any h in Q H orthogonal to v,
[
  B_a h=B_1 h quad(ale1).
]
In particular B_1 is orthogonal to v. Define fixed projectors
[
 O=Q-|v\rangle\langle v|/\|v\|^2,qquad
 E=O-B_1=(Q-B_1)-6(Q-B_1)|x_0\rangle\langle x_0|(Q-B_1).
]
Both are globally positive because these are differences of nested projections, not a signed calibration on a code. They are finite expressions in existing Response projections, including the binary root-shell projector. O includes the ordinary binary downstream subspace; E is the four-ary emission detector. Both annihilate x_0; E fixes r_1. E is the projection onto states in Q H annihilated by all enclosing binary spine cuts.

To prove no return for the whole O H, not just for the prepared orbit:

1. W fixes O H. The senary partner contains Q. Its reflection is the identity here, while the binary base projection acts as B_1 on O H and hence preserves it. Its two binary reflections square away.
2. U maps O H into itself. It shifts B_1 into the next nested binary cut. E H shifts into Q H and remains orthogonal to every enclosing binary cut by transport covariance, so remains in E H.
3. T preserves O H. Its two axes lie in Q H and are perpendicular to v by the exact binary shadow formula above. Hence T fixes v and preserves its orthogonal complement inside Q H.

Consequently any readout or subsequent processing that stays in O H cannot send amplitude back to the held line. More precisely, for all n>=0 the pulled-back held projector L^{*n}|x_0><x_0|L^n is supported in (O H)^perp. If one *compares* with a nonselective E/(I-E) projection, it leaves every such later held readout unchanged. No such monitoring is needed in the actual evolution. An arbitrary instrument that injects states outside O H is not covered.

## 4. Every emitted mode remains exactly readable

Let r_j=U^(j-1) r_1 for j>=1. These modes are unit and lie in E H. T does not reprocess r_j for j>=2. For an explicit check, let k=j-1. Restricted to the four-ary sector at j, the old front Q_n^(1) acts as Q_max(0,n-k)^(j): cuts above contain it and cuts below split into the corresponding front and disjoint cuts. Hence
[
 Q_n^{(1)}Q_m^{(j)}x_j = Q_{\max(m,n-k,0)}^{(j)}x_j .
]
The right side has binary shadow proportional to x_j. Its pairing with x_1 is zero. Since a,b and r_j are finite linear combinations of the corresponding vectors, r_j is orthogonal to both axes of T. The same argument for any earlier anchor proves r_i perpendicular to r_j for i!=j. This proof uses only nested/disjoint Response projectors and the exact shadows, not an added symmetry operation.

Thus Lx_0=c x_0+d r_1, Lx_(-1)=-d x_0+c r_1, Lr_j=r_(j+1). For the initialized holding mode,
[
 L^n x_0=c^n x_0+d\sum_{j=1}^n c^{n-j}r_j,
 qquad
 \|P_{x_0}L^n x_0\|^2=(16/25)^n,qquad
 \|E L^n x_0\|^2=1-(16/25)^n .
]
Because O H is forward invariant under L, L* O L-O is itself a globally positive projection (nested projections). It gives the one-step increase of outgoing weight. On this initialized orbit O and E agree and the increments are (9/25)(16/25)^n. This is an exact energy identity, not an event probability axiom.

## 5. The autonomy boundary

For an arbitrary preparation the held row is exactly a_(n+1)=c a_n-d b_n with b_n=<x_(-1), L^n psi>, and the fresh emission row is e_(n+1)=d a_n+c b_n. The rank-one held return kernel vanishes identically since the exit is in O H. Nevertheless a new incoming amplitude is not determined by the regional past.

Indeed x_(-1) is perpendicular to both x_0 and O H. Their sum is forward invariant. Thus the orthogonal incoming modes i_k=L^(-k)x_(-1) are invisible to holding and to both downstream projectors until arrival. For i_N and i_(N+1), the history through step N is identical and entirely dark. At step N+1, the first gives held weight d^2 and detector weight c^2; the other gives zero for both. The sharp worst-case next-held-weight error for a dark normalized history is d^2/2=9/50 (the row formula caps it by d^2 before the prediction). The two detector weights give at least c^2/2=8/25 prediction error for that history; no sharp universal next-E bound is claimed. On the prepared intrinsic scattering bank generated by these incoming, held and emitted modes, the two-by-two update and visibility are exact.

Evidence: 2,241 independent exact arithmetic assertions for the routing and conservation identities, plus the carrier proof above. No new Lean target or production change is claimed. The selected carrier, word, detector anchor and geometric iteration give an existence test, not a canonical dynamics, thermodynamics, measurement instrument, or event law.
