# Phase 3.0102 — Fixed arity obstruction and actual persistence readouts

## Evidence and status

Host 3.0101 integrated 48 Phase3_0100 public declarations (including the real scalar commutant) with 2122 jobs and no warnings, and isolated all 23 Phase3_0101 declarations after two proof-only module fixes. All six delivery hashes, 1976 baseline source hashes and both raw axiom-profile groups matched. Actual graph delta: 48 N, 765 T, 1745 V. Corrected isolated sources are configured for integration; no new candidate is a productive kernel result. There is no local Lean/Lake executable. The classical comparison remains separate.

## A. Fixed-arity crossings are excluded globally

Claude's suggestion to investigate crossed equal-arity anchors requires correction. The actual `R251Cross` in `R251_SectorGeometry.lean` includes `TreeN.PathLT b f`, `a = r249Base o b`, and `d = r249Deep o b f (x::rho)`. Both anchor arity fields are explicit. Therefore a.b=d.b excludes both orders of R251Cross, at any roots. By productive `r251_square_iff_not_cross` and `r251_commute_iff_not_cross`, all same-arity sector projectors commute and their two-reflection steps square to the identity. This is stronger than the two test lemmas in the host archive, which concern nested and same-root chart descendants.

The new FixedArityDynamics candidates derive this obstruction, then induct on actual R181ResponseExpr using the existing add/scale/evaluation rules. The whole fixed-arity expression algebra is commutative. If a G716 history contains only anchors with the same arity field as a, then P_a T_L = T_L P_a. G716 energy preservation yields E(P_a T_L U)=E(P_a U), for every U, every finite such history and every root. This is exact occupation persistence, not finite metastable escape. For U in the range of P_a the whole orbit remains in the range; it need not be a fixed vector.

G537 defines a<=d with a.b<=d.b. In a binary cone the root arity field is zero, so every generating anchor has arity field zero. Consequently its entire regional response algebra is commutative (including the scalar exterior block), not just its marked finite chart subalgebra. The two binary-cone candidates use the actual quotient algebra and `r181AlgebraRep_injective`. A compatible complex Hilbert realization and weak closure would give an abelian type-I algebra. Atomicity, completeness of shell projections, and the mixed-arity regional classification are separate obligations. Nothing contradicts the productive global scalar commutant: the global algebra uses all arities.

## B. Actual iteration and the existing action continuants

R240_ModeTransfer already supplies the exact normalized rotation-plane step and iterate (`r240_mode_step_U_pair`, `r240_mode_step_Z_pair`, `r240_mode_iterate`). R240_ConcretePairs supplies the constructive real normalizer for a positive rational lambda(1-lambda). We do not duplicate this dynamics or introduce an external square-root field. G571 gives transversality and energy equality for the normalized complex direction J U. G572 defines the actual plane xU+yJU.

AngleIterationReadout derives the projector readout xU, residual yJU, its energy y^2 E(U), the unit coordinate, and the actual G565 iterate readout from R240. AngleContinuant proves the imaginary-coordinate recurrence of the existing R240 powers using a small polynomial certificate; it identifies the coefficient with the existing Phase3_0099 ActionContinuant pair. For a rational angle eigenvalue l with eta=l(1-l)>0, a=2l-1 and n>=0, the actual candidate result is

    E(R_a T^n U) = 4 eta * D_(n-1)^2 * E(U)

where D_-1=0,D_0=1,D_(j+1)=2aD_j-D_(j-1), implemented as `(cnnaActionContinuantPair a n).1`. No analytic trigonometric assumption is needed. The square-root normalization cancels from the rational energy readout. The actual state U and OmegaHaarAngleMode predicate are explicit.

MonitoredAngleIteration extends the corrected 3.0101 monitored state on the real named carrier using the actual tail-first list evaluation. For n repeated pairs, the retained state is (2l-1)^n U and its energy is ((2l-1)^2)^n E(U). These are new static candidates, not kernel-certified yet. The inequalities and finite first-exit witness are still mathematical obligations on these exact readouts.

## C. Positive nontrivial spectral gap when the smaller arity is fixed

Use productive R249C_lambda_closed and the three-projector decomposition R249C_path_decomposition, together with R251's geometric reduction. For a crossed pair of smaller arity q>=2, larger arity f>q and nonempty path length k>=1, the unique intermediate eigenvalue is

    l = (f-q)/(f-1) * (1-q^(-2k))/(q+1).

The other compression eigenvalues are 0 and 1. Both factors are increasing in f and k respectively (for fixed q). In particular (f-q)/(f-1)>=1/q, and 1-q^(-2k)>=1-q^(-2). Thus

    (q-1)/q^3 <= l < 1/(q+1).

Equality on the left occurs at f=q+1,k=1. It is not possible to drive the intermediate angle eigenvalue to zero by increasing the partner arity or by taking deeper roots at fixed smaller arity. The limit in depth actually increases the eigenvalue. With either arity fixed, the possible smaller arities are bounded and nontrivial intermediate eigenvalues have a positive lower bound. This is an obstruction for the specific pure angle modes of a two-projector step, not a uniform exit bound for arbitrary superpositions or for arbitrary composed histories.

For the pure intermediate modes, the half-exit witness remains bounded above by 8q: for l<=1/8 the rational argument in 3.0101 uses eta>=7/(16q^2) and the upper bound l<=1/8, not equality with the adjacent case. For 1/8<=l<1/3, the first escape energy delta=4l(1-l)>=7/16. If delta<1/2, step two gives 4delta(1-delta)>=7/8. Hence no unbounded pure-mode half-exit lifetime at fixed smaller arity in the elementary two-reflection dynamics. The monitored half-survival is at most q^2, since delta>= (7/4)/q^2 for l<=1/8, and for larger l it is at least 7/16. Bernoulli applied to (1-delta)^(-n) gives the upper bound. These mathematical inequalities have not been formalized in Lean here. For mixed spectra, tiny intermediate-mode mass can prevent any half-exit, or threshold fine tuning can delay it: do not extend pure-mode bounds to arbitrary states.

A fixed regional arity can still be studied with histories involving other arities. Products of several noncommuting steps may have small effective rotation defects; this is not guaranteed by the above. Grouping a long history into a new macro-step can hide excursions, and does not establish a longer lifetime measured in elementary steps. For a fixed arity throughout every generator no such exit is possible.

## D. Robust high-exit witness for the adjacent-arity family

For the actual unit angle mode with l=(q-1)/q^3 and eta=l(1-l), use the rational sign-adjusted coordinates X_n=(-1)^n x_n,Y_n=(-1)^n y_n. They satisfy X^2+eta Y^2=1 and the 3.0101 recurrence with c=1-2l. The half-exit occurs by 8q (proved in the previous research report). While X>0, Y>=0, the update X'=cX-2eta Y is decreasing and Y'=2X+cY stays nonnegative. Before the first sign crossing this propagates from X_0=1,Y_0=0. At and after a half-exit with X>0, Y^2>=1/(2eta); as long as X remains positive, monotonic X and the energy identity keep Y nondecreasing. Then X-X'>=2eta Y>=1/(2q), since its square is >=2eta>=7/(8q^2). A sign crossing X_j>0,X_(j+1)<=0 therefore occurs by 10q (if already crossed earlier, use that crossing).

On the sign-adjusted plane the step differs from the identity by squared distance 4l on a unit vector, since c^2+4eta=1 and 2(1-c)=4l. Hence (X_j-X_(j+1))^2<=4l. If both X_j^2 and X_(j+1)^2 were >l, their opposite signs would give a difference squared >4l. Thus at one of these two actual steps,

    residual energy >= 1-l >= 7/8.

This establishes a strict margin beyond the half-exit, not just a threshold touch. It gives a robust result on the actual named normed carrier: for any unit V with ||V-U||<=1/8, the fixed T^n isometry and residual contraction yield

    | ||R_a T^n V|| - ||R_a T^n U|| | <= 1/8.

For n<=q/4 the perturbed residual norm is <=5/8, so its energy <=25/64<1/2. At the high-exit step <=10q, residual norm is >=7/8-1/8=3/4, using sqrt(7/8)>=7/8, hence energy >=9/16>1/2. This is robust finite-window regional persistence followed by a threshold exit, including perturbations not restricted to the invariant plane. The proof uses the named norm and isometry; its quantifiers are conditional on unit angle mode and same fixed history. Not yet kernel-formalized. The actual later return remains compatible with global reversibility. Perturbing the history itself requires a separately controlled cumulative step defect, not inferred from initial-state robustness.

## E. Monitored first-loss weights and DRP

Let K=P_a T and B=(I-P_a)T. On a compatible adjoint carrier, K* K+B* B=I follows from P_a orthogonality and T isometry. The effects for first discarded part at step j and retained part after n steps are

    E_j=(K*)^(j-1) B*B K^(j-1),    F_n=(K*)^n K^n.

They are positive; sum_{j=1}^n E_j+F_n=I by telescoping. This is the operator version of the already isolated p3cy_monitored_energy_budget. On the unit angle mode, retained weight is s^n, s=(2l-1)^2, and first-loss weights are (1-s)s^(j-1). The finite normalization is exact; since 0<=s<1, the limiting weights sum to one. In a classical scalar comparison, the weighted mean step number is 1/(1-s), variance s/(1-s)^2. No stochastic event, hazard rate in physical time or actual detector occurrence follows from these deterministic weights. The infinite sum, general effect family and weighted moments need separate formalization. Unmonitored exit is oscillatory, not a waiting-time distribution.

A fixed isometric global evolution preserves norm distance. Therefore it cannot magnify two globally nearby normalized state vectors into arbitrarily well-separated global records, even with arbitrarily many steps. A local projection is contractive; state effects have corresponding continuity estimates. Detector amplification needs a distinct preparation/interaction mechanism or a justified coarse description; it cannot be inferred merely from a small regional component or from a large count of iterations. This is a useful obstruction for the DRP/metastability bridge, not an impossibility of all measurement models.

## F. Checks and remaining work

EXACT_CHECK.py executed 57931 exact rational/integer assertions. It uses explicit Gram-selfadjoint idempotent projectors, their independently multiplied reflections, continuant comparison, exact integer exponent threshold search, finite first-loss budgets, rational perturbations and finite laminar-mask controls. It is a scalar reference model, not execution of Omega's completed carrier. The fixed-arity obstruction rests on actual source definitions and the productive R251 theorem, not these model checks.

New candidates: FixedArityDynamics (11), AngleIterationReadout (6), AngleContinuant (4), MonitoredAngleIteration (6). The 27 declarations are static. Host-check all candidates including private proof constants, and integrate corrected 3.0101 first. Keep binary atom exhaustion, regional mixed-arity classification, actual classical complex realization, state spectral moment, time-refinement group and continuity, adaptive HS identification, and general Schur obligations open. The 3.0101 entropy bound remains valid only for compatible diagonal spectral weights with moment control; no stronger moment claim. No new physical selection or continuum axiom. The release census blocker is not discharged.
