# Phase 3.0113 — Uniform confinement, primitive-word grammar and trace obstruction

## Scope and host evidence

The input is the full 3.0112 project. All 2026 source hashes of the delivered 3.0112 baseline match. The seven 3.0111 modules are productively integrated; the five 3.0112 modules with 38 public declarations passed the isolated host check without corrections. Configure those five sources unchanged for integration, not as already integrated. The scoped graph delta is exactly the supplied 31 N, 650 T and 1356 V records. The scoped premise export contributes 47 records. No candidate edges are added to the kernel graph. The original host review, baseline, status and logs are retained verbatim. Lean 4.35.0 remains authoritative; no local kernel execution is claimed.

## Reuse first

The entire input Lean corpus (2111 files) was scanned lexically; the selected interfaces were read in the actual source, not reconstructed from theorem names. The inventory and source map give the exact paths, line numbers and source hashes. A full semantic review of every theorem is not claimed.

- R253_TwoInvolutions and R251C_DihedralNormalForms already formalize the normal forms of words on two fixed involutions and classify the actual two-sector groups. R251_SectorPeriods classifies commuting, exceptional finite (order six for the product) and aperiodic cases. Reuse these, not a second dihedral theory. Two arities are not the same thing as two fixed sector anchors.
- FixedArityDynamics supplies commutation of arbitrary expressions restricted to one arity. G716 provides the original reflection expression and the even-length history grammar; G563 supplies each original reflection's involution and isometry. The new word interface admits individual letters, including odd words. The proof of the fixed-arity involution law is one list induction using the existing regional-expression commutation law.
- The host-tested J1 source is adopted with a new declaration name; the copied proof is unchanged. The new file is not locally kernel-tested. G598/G659 and 3.0112 GeneratedWord supply generated reflections. RankReadout reuses them: one rank reflection transforms three exact pairings by a closed scalar expression, and the existing echo and commutator expressions transport these readouts. This works with rational normalization of equal-energy unnormalized residuals, not an assumed square root in the Lean carrier. It is an exact compositional matrix-action interface, not yet a kernel proof of the expanded polynomial axis formula or of operator norm estimates.
- G730 (word rotation obstruction) separates transports from algebraic generation. R249_AncestorSpectrum and R249C_PathProjectors supply the actual crossed-sector angle mode and closed eigenvalue; AngleIterationReadout supplies the actual iteration. HistoryPersistence supplies the pre-existing additive leakage budget. The new uniform bound does not require the additive budget to grow with the iteration count.

## Exact axis and a uniform bound at every prefix, for all iteration counts

Use the previous actual residual model when its geometric witnesses and named carrier map are available: a,b orthonormal, m unit, <a,b>=0, <a,m>=<b,m>=h=p^(-s), 0<h<=1/4. G=[[1,0,h],[0,1,h],[h,h,1]] is positive definite. The normalized notation is analytic; the corresponding rank operators on equal-positive-energy rational vectors use the explicit inverse norm witness already formalized in ResidualCells/ResidualProjectors. Let S_X=I-2X, C=(S_M S_A)^2 (S_M S_B)^2 (S_A S_M)^2 (S_B S_M)^2. The Lean sign convention 2X-I differs by a global sign at odd prefixes only. No extra projection or state reset is applied.

In the oblique basis a,b,m, each factor is I-2e_i G[i,:]. Direct exact polynomial multiplication yields the fixed vector

    v = (2h(1-2h^2), 2h(1-2h^2), (1-4h^2)^2),
    C v = v,
    N = v^T G v = 1-16h^4+32h^6.

The first two coordinates in the orthonormal basis a,b,e3 with e3=(m-h(a+b))/sqrt(1-2h^2) are K=h(3-12h^2+16h^4); the last is sqrt(1-2h^2)(1-4h^2)^2. Define E=projection onto span(a,b), and delta^2=2K^2/N. The fixed axis has unit vector q=v/sqrt(N), with ||E q||=delta. On the three-dimensional span C is a proper orthogonal map fixing q. Its perpendicular plane is exactly invariant. Outside the three-dimensional span the complete word acts as identity.

In execution order, the horizontal coordinates of all 17 prefix images of the same (unnormalized) axis have the following pairs (L=h(1-4h^2), M=h(3-8h^2)):

    (K,K), (L,L), (L,-L), (M,h), (M,-h),
    (h,-M), (-h,-M), (L,-L), (-L,-L), (-L,L),
    (-M,-h), (-M,h), (-h,M), (h,M), (-L,L), (L,L), (K,K).

These are polynomial identities, verified coefficientwise in EXACT_CHECK.py. For 0<h<=1/4, |L|<=h, |M|<=3h, K>=9h/4. Thus every prefix F_j satisfies ||E F_j q||^2<=2K^2/N=delta^2, since the nonendpoint horizontal squared sums are <=10h^2 and 2(9/4)^2>10.

For x in ran E with norm one, decompose x into its q-perpendicular component and its q-component. The latter has absolute coefficient <=delta. C^n fixes q and preserves q-perp. On the three-space, the norm of (I-E)F_j on q-perp is ||E F_j q||, by orthogonality of F_j (the complementary output direction is one-dimensional). Therefore for every integer n>=0 and each prefix j,

    ||(I-E)F_j C^n x|| <= min(1,2 delta),
    ||(I-E)F_j C^n E||^2 <= min(1,4 delta^2) <= min(1,(384/5)h^2).

For the last bound, K<=3h, N>=15/16. This is a uniform analytic theorem, not a sampled inequality and not a Lean theorem. It improves the previous finite-horizon bound by exploiting an exact invariant tilted plane. The individual line a can still exchange weight with b; the pair does not attract exterior states. Neither the exact tilted plane nor the word is intrinsically selected by Omega. All prefixes here are generated rank reflections, not original sector letters.

## Exact angle and finite-step transfer certificate

On the active plane, tr(C|plane)=tr(C|three-space)-1=2-256h^4(1-2h^2)N. Write L0=128h^4(1-2h^2)N; cos(theta)=1-L0. For 0<h<=1/4, 0<L0<1/2, so the positive principal angle is in (0,pi/3). The orientation relative to the axis above is positive: the orthonormal (2,1)-(1,2) skew entry equals 32h^2(1-4h^2)^3(1-2h^2)(1+4h^2-16h^4)>0, verified polynomially. Thus theta~16h^2. The unit axis q has equal a and b components delta/sqrt(2), and e3 component sqrt(1-delta^2). Rodrigues gives

    <b,C^n a> = (delta^2/2)(1-cos(n theta)) + sqrt(1-delta^2) sin(n theta).

At n nearest pi/(2 theta), sin(n theta)>=cos(theta/2)>0. Consequently a rigorous nonvacuous rational lower bound for the transfer weight is

    |<b,C^n a>|^2 >= (1-delta^2)(1-L0/2).

For h=1/8,1/16,1/32,1/64 these lower bounds are approximately 0.73985, 0.93094, 0.98250, 0.99561 respectively (display approximations). The exact bound is independent of a floating-point iteration count. There is also arbitrary-accuracy transfer for each fixed rational h in (0,1/4]: the trace on the active plane lies strictly between 1 and 2 and is rational, hence nonintegral. A finite-order rotation has algebraic-integer trace, so the angle is an irrational multiple of 2pi. Its integer powers are dense on its circle. The vectors a,b have equal axial projection and norm, hence belong to the same circle orbit. This is recurrence/dense coherent exchange, not attraction or relaxation; exact discrete transfer is not asserted.

## Primitive-word obstruction: fixed arity and two fixed binary/ternary anchors

A finite product of commuting involutions is involutive, as are all single-arity original words. The full fixed-arity generated group has exponent dividing two. J1 supplies the same obstruction for generated projector echoes within that arity. The result does not select a preferred arity.

For two *fixed* original sector reflections, reuse R251C_haar_group_cases and R253 normal forms. Odd/reflection-coset words are involutions and therefore cannot equal C for rational h as above. Commuting pairs cannot either. Crossed pairs must pass a trace test on the actual R249 angle plane: if a power of their product equals C globally, its nontrivial active plane must coincide with the moved two-plane of C. This is because C-I has rank two, the R249 angle plane is invariant and its power is nonidentity for the aperiodic rational trace. Equality forces equality of the two-plane rotation traces, even if an additional endpoint obstruction would also apply. No trace equality is sufficient for equality of the actual operators.

For binary/ternary anchors with crossing depth k>=1, the R249 closed angle parameter is lambda=(1-4^(-k))/6. The rotation trace is t=4 lambda-2=-(2*4^k+1)/(3*2^(2k-1)). Its reduced denominator is 2^(2k-1), since 4^k=1 mod 3 and the reduced numerator is odd. The reduced denominator of the target trace for h=2^(-s), s>=2, is 2^(12s-14), obtained by factoring the powers of two in 256 h^4(1-2h^2)N. For any reduced rational t=A/B, B>1, the recurrence P_0=2, P_1=t, P_(n+1)=t P_n-P_(n-1) implies P_n has exact reduced denominator B^n for n>=1: the integer numerator is A^n modulo B. Negative powers have the same trace. Thus a necessary condition is

    |n|(2k-1)=12s-14.

For each s this reduces the infinite search over k,n to finitely many exact divisor checks. EXACT_CHECK exhausts all such possibilities for 2<=s<=64. Only s=2,k=1,|n|=10 is a trace match; for 3<=s<=64 the two fixed binary/ternary anchors cannot produce C as a global operator. The s=2 trace equality is a negative control against a universal trace-only obstruction and does not establish a synthesis. No all-s claim, no claim for arbitrary arity pairs or more than two fixed anchors, and no operator identity for the trace match is made. The binary and ternary labels refer to the physical arities 2 and 3, not the internal offset TreeN indices.

## A necessary all-state primitive-prefix constraint

Let E have finite rank, and W_j be a sequence of prefixes of an arbitrary orthogonal word, W_j=S_j W_(j-1), W_0=I. Let ell_j=||(I-E)W_j E||. Since E and W_j E W_j* have equal finite rank, their projection gap equals ell_j (principal angles, or the two off-diagonal projection norms). Hence

    ||(I-E)S_j E|| = ||S_j E S_j* - E|| <= ell_(j-1)+ell_j.

This follows from the triangle inequality and conjugation by S_j. Any original letter that leaks norm eta from some unit vector in E imposes max(ell_(j-1),ell_j)>=eta/2 on *all-state* prefix confinement, wherever the letter occurs. Dot's explicit ternary letter with weight 7/16 therefore imposes a prefix worst-state weight >=7/64 if it appears in the word; at the first letter the lower bound is 7/16. This is a lower bound for uniform operator confinement on the two lines, not for one special initial state, and not for the enlarged four-mode cell. This furnishes a test of original alphabets without assuming that all primitive letters are bad. The global norm-gap argument is analytical; no Lean theorem is claimed here.

## Remaining obligations

Determine whether any larger alphabet of original sector reflections can synthesize or approximate the word with small prefix leakage on a regionally defined enlarged cell; use the actual angle/normal-form theory and carrier, not generic controllability alone. The fixed-arity no-go does not imply a dynamical choice of arity. Inspect the primitive word/action and Hamiltonian or Lagrangian selection theories independently. No particle, physical time, preferred arity or collapse has been introduced. The static all-arity Hankel truncation still requires a carrier-preserving coherent operator map. Exact persistence of a subspace does not imply spontaneous formation of a local unit. The uniform all-n bound concerns a deliberately chosen generated word, not general states or physical metastability.
