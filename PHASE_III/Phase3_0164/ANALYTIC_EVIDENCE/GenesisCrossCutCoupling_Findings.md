# The all-grade flag form on Omega Response

Baseline: CNNA 3.0163, archive SHA-256 `cc70ff7bc8eafdf7316e2a65c057674a1018c030af1e43e7fa9f76de9dcf41bb`; detached dependency: `GenesisFlagCoupling.lean`, SHA-256 `27e5be75e8fa08d2287eee8fa74e8c255777d299a365a5283a3caaeb497becea`. Actual physical arities are denoted by integers at least two; the native stage starts at zero.

**Analytical result.** For the same compatible Hilbert realization as 3.0163, the unweighted sum of the preceding cut forms over every grade is densely defined and closed. It has a positive self-adjoint operator, with zero kernel and no positive spectral gap. In fact zero belongs to its essential spectrum. These assertions are analytical, not a native Lean construction of the infinite form. The finite structural bridge uses the named global Response completion.

## 1. Operator reduction, not support-distance substitution

Let A_(u,i)=P_i(u)-P_(i-1)(u), with P_1=0. For the edge u→v=uc, put V_(p,j)=[P_p(u),A_(v,j)]. Hence

    [A_(u,i),A_(v,j)] = V_(i,j)-V_(i-1,j),
    sum_i ||[A_(u,i),A_(v,j)] x||² <= 4 sum_p ||V_(p,j)x||².

The bound holds first for every finite initial parent window. Endpoints are included; the native row induction keeps an extra 2||V_(m,j)x||² on the left. No estimate that discards phase is used to rearrange the commutator itself.

If c>=p, sectors of higher arity at v are disjoint from P_p(u). If c<p, all sector commutators [P_p(u),P_q(v)] with q<=p vanish by nesting or disjointness. For q>p the actual one-edge R249 evaluation eta_(p,u,c) is unit, and the crossed dyads give

    [P_p(u),P_q(v)] = |eta><Q_q eta| - |Q_q eta><eta|,
    Q_q = P_q(v).

Here Q_q eta is precisely the R249 profile. Thus V_(p,j)=0 for j<=p. For j>p it is the same wedge with theta_(p,j)=A_(v,j)eta; the common j=p term may be subtracted because Q_p eta=0. Orthogonality of flag cells gives sum_j ||theta_(p,j)||²<=1. These are native Response operators. In the compatible gradient realization the profile is (p-1)/p times R_p(v)-R_q(v), where R_k(v) has gradient k^(-n) on a selected edge whose endpoint is n steps below v. R_k is used only as ambient gradient bookkeeping, not as a claimed named Response state. The radial formula is the R248C pure/exit difference used in the complement geometry review. The one-edge native equality of Q_q eta with the R249 profile connects the operator side, not a native verification of the full gradient calculation.

## 2. Density and closedness across all grades

Take a single balanced a-Haar block x based at w, grade d. Let Q_h(x) be the sum over all edges whose parent is at h, and all flag cells as in the previous round.

For h>=d, both flag families of a cut have ambient gradient support below h. The two-order Bessel proof therefore bounds Q_h(x) by 4 times the tail edge energy of x at h. This is 4 a^(-(h-d)) ||x||². Indeed moving one grade into a selected branch multiplies each edge amplitude by 1/a and increases the edge count by a. Projecting the ambient gradient to its tail for this bound does not require the gradient tail to be a Response vector.

For h<d only the ancestor u of w at h can contribute. Write k=d-h-1. In the wedge representation, eta at u and radial atoms at its children encounter x only by reaching w on the pertinent selected path. If an arity r>=a reaches w, its radial pairing with x is zero: every one of the a children contributes the same factor times its coefficient, and the coefficients sum to zero. If it does not reach w, the pairing is zero by support. Thus when p>=a all wedges kill x. For p<a there are finitely many admissible c. The eta coefficient is O_x(2^(-k)); for j>p the theta coefficients are differences of two R249 profiles. Their pairings with x vanish for j>a, and their finitely many remaining pairings are O_x(2^(-k)) by the radial scaling. The orthogonal theta norm budget controls the sum over arbitrarily many j multiplying the eta coefficient. Consequently Q_h(x)=O_x(4^(-k)) in the past. This is a fixed-block estimate, not a uniform bound for all unit packets.

The sum Q(x)=sum_h Q_h(x) is thus finite on the linear span of all local Haar blocks. This span is dense on the compatible Response Hilbert realization by the sector block decomposition and density of the union. For closedness, write Tx=([A_(u,i),A_(v,j)]x) into the Hilbert direct sum, with maximal domain of square-summable values. If x_n converges in Response norm and Tx_n converges in the direct sum, every individual coordinate converges to the corresponding bounded commutator applied to x, so T is closed. Q(x)=||Tx||² is the closed positive form of L=T* T (equivalently, [Kato, first representation theorem](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kato1.pdf#page=346)). No proof of boundedness of L or that the Haar span is a *form core* is claimed.

All grades enter with the same coefficient one. Any unitary permuting the actual oriented edge/arity flag data permutes the summands, hence preserves both the form domain and Q. In particular longitudinal Response transport is a symmetry of this single form, although it moves individual Q_h. The full normalizer of the represented flags is not classified.

## 3. A quantitative gap obstruction for this very form

Let x_a be the normalized a-Haar contrast at a spine node w between child labels a-2 and a-1, for a>=3, and write p=a-1. Its nonzero coefficients have magnitude b=sqrt(a/(2(a-1)))<=1. Its norm is one. The following bounds refer to the unchanged global form.

**Past h<d.** The only radial arity with a nonzero pairing is p. Indeed arities <=a-2 include neither branch and arities >=a include both with equal factors. The exact magnitude of the pairing with R_p(w) is b/p, by the incoming edge plus its radial tail, or directly from the radial Gram `<R_p,R_a>=1/(a-1)`. At the child v on the spine it is beta=(b/p)p^(-k), and at all other children it is zero.
* For smaller parent arity r<p the eta coefficients are zero. Only j=p,p+1 can contribute, and only on the spine child v. Each absolute theta coefficient is at most beta. All r=2,...,p-1 therefore contribute at most 2(p-2)beta² to the sum of ||Vx_a||².
* For parent arity p, eta coefficients across the p children are proportional to 1 and -1/(p-1) against the spine branch, with prefactor (p-1)/p times beta. The sum of their squared magnitudes is at most beta². Also only j=p+1 at the spine child can have a nonzero theta pairing, bounded by beta. Bessel and ||a-b||²<=2(||a||²+||b||²) bound this row's contribution by 4beta².
* All larger parent arities give zero. After the row estimate, Q_h(x_a)<=8p beta² <= (8/p)p^(-2k).

**Anchor cut h=d.** The order in which the child flags act first contributes at most 1/a to the sum of product energies. For the opposite order, the only nonzero parent flag components applied to x_a are y=P_p(w)x_a and x_a-y. Here y is entirely a p-Haar block at w: all proper descendant p-Haar pairings vanish by the balanced pairing with the a-radial profile. Thus its tail energy below d+1 is at most 1/p, and the tail energy of x_a-y is at most 2/a+2/p. The same two-order commutator estimate gives Q_d(x_a)<=6/a+6/p.

**Future h>d.** Section 2 yields sum_(h>d) Q_h(x_a)<=4/(a-1). In fact each successive future cut divides the energy by a: in each active root the tail gradient is proportional to the same radial a-profile, and the next grade has a children with amplitude 1/a times that coefficient. In the past each step away from w divides Q_h by p² since all surviving input pairings scale by p^-1 and the edge families and wedges translate identically. Both identities hold with fixed uniform arity cutoff as well as after monotone exhaustion. In particular the full grade sum is exactly

    Q(x_a) = Q_(d-1)(x_a)/(1 - p^(-2)) + Q_d(x_a) + Q_(d+1)(x_a)/(1 - a^(-1)).

Bounding the three terms gives Q(x_a)<=27/(a-1).

The kernel is zero in this realization. If Q(x)=0, every constituent commutator kills x. Finite telescoping in both arities gives [P_p(u),P_(p+1)(uc)]x=0 for every p,u,c. The unit R249 angle readout implies <eta_(p,u,c),x>=0. These one-edge evaluations span each local Haar block, and their union is total. Hence these small energies cannot be explained by approaching a nonzero nullspace. The even-a contrasts have disjoint gradient supports at w and are orthonormal. Their form energies tend to zero; for each epsilon>0 the spectral projection below epsilon must have infinite rank (its squared norm on x_a is at least 1-Q(x_a)/epsilon). This excludes a positive gap and a finite-multiplicity isolated spectral bottom.

Adding the positive longitudinal defect ||(U-I)x||² still cannot create a gap. Along the spine the translates of each x_a are orthonormal because their high-side branches are disjoint. A normalized packet of n consecutive translates has transport defect energy 2/n. The bound on ||T x_a|| and the triangle inequality give form energy at most 27n/(a-1). Taking a much larger than n (e.g. a=n²+2) sends both contributions to zero. This uses the same translated response modes, not primitive-tree metric dynamics.

## 4. Evidence boundaries

The finite Lean source proves the stage-to-flag difference, exact row estimate, and binary past darkness when both arity-two sectors fix the state; the one-edge dyad bridge reuses the existing CrossedDyads. General high-arity gradient estimates, the infinite form, its symmetry as an operator, and the essential-spectrum statement are analytical. `check_crosscuts.py` checks rational full-tail energies for finite arity rectangles and finite ranges of cuts, plus the exact geometric ratios on the high-label contrasts; it uses the archived `ANALYTIC_EVIDENCE/FULL_INTERACTION.py` formulas without running its plots. This does not certify the full spectrum by finite sampling. No dynamics, time-scale, mass or spontaneous symmetry breaking is posited.
