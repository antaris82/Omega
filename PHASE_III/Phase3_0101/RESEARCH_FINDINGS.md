# Phase 3.0101 — Persistence, metastability, and response monitoring

## Evidence and scope

Host 3.0100 integrates 42 Phase3_0099 public declarations and confirms all 48 corrected Phase3_0100 declarations in isolation. All six delivery hashes, 1972 source hashes, both raw axiom-profile groups, and the actual graph append (42 N, 742 T, 1448 V) were checked. The four isolated modules are configured for integration. The real scalar commutant theorem is an isolated kernel result on its named carrier, not a von Neumann classification. No new axioms or classical imports are introduced. The 23 new public declarations in four files are static proof candidates; there is no local Lean/Lake execution. The 30698 exact assertions concern reference scalar planes and finite schedules, not execution of Omega's completed carrier.

## A. Quantitative persistence on the actual named carrier

Use G716's `r186HistoryExpr` and `r186History_energy`, G717's `r186History_commutes`, R85's constructive energy norm N, and R87's metric d. For a regional projector P_a, write R_a=I-P_a using the existing residual. For an actual history T, define

    defect_a(T,U) = d(R_a T U, T R_a U).

The triangle inequality and energy isometry give N(R_a T U) <= defect_a(T,U)+N(R_a U). This is a state-specific estimate, not an assumed uniform operator-norm estimate. For a list of reflection pairs, G716 evaluates its tail before its head. Sum the actual single-pair defects at the actual intermediate states in that order. Then

    N(R_a T_L U) <= budget_a(L,U)+N(R_a U).

For U=P_a U, the residual energy is at most budget^2. In particular a certified upper bound epsilon per step yields n^2 epsilon^2. On normalized states with relative residual tolerance tau, n^2 epsilon^2 <= tau guarantees retention of at least 1-tau. The norm, residual and carrier are reused, not replaced. Exact local histories have zero defect by G717, hence infinite persistence; this provides a negative control against inferring escape merely from a small defect. For unnormalized U the bound is absolute, not a probability.

New HistoryPersistence candidates formalize this finite budget and its nonnegativity. The remaining obligation is to derive small defects and finite escape from actual structure rather than postulate them. Section C gives such a mathematical family, with a part of the proof now expressed in Lean candidates.

## B. Monitored response is not the reversible history

For each reflection pair apply the actual G716 step, then project onto P_a. Keep the unnormalized retained vector; do not silently renormalize it. Define monitored state recursively in the same tail-first order and record the actual discarded residual energy at each step. By G555 and G716,

    E(U_initial) = E(U_retained) + sum_j E(discarded_j).

Each term is nonnegative. The new MonitoredResponse candidates express this identity. A normalized initial state therefore defines an algebraic budget of first discarded components and remaining weight. A full multi-outcome effect algebra and identification with DRP reaction rates are still open. Repeated projection is a selected effective process, not an intrinsic loss of global energy or a derivation of the measurement postulate. In particular the unmonitored state can leave and return to a region. A stable regional observable need not imply a nearly fixed vector.

SectorPersistenceObstruction uses the isolated global scalar commutant, one unit eta vector inside the cone, and the omitted incoming edge unit outside it. A sector projector cannot commute with every sector projector: its scalar would have to be both one and zero. The statement is a constructive negation of universal commutation, not an existential counterexample obtained by classical negation elimination; not a claim that every history destabilizes every state.

## C. A derived family of long-lived regional occupations with actual eventual escape

This is the principal new mathematical finding. In R249_AncestorSpectrum, `r249_eta_angleMode` gives an actual angle eigenvector for P=r249Base(o,b) and Q=r249Deep(o,b,d,[c]). The second anchor is rooted at the selected child and has arity q+1 when the first has arity q=b+2. The actual depth-one vector u=r249Eta(o,b,[c]) has energy one by r249_eta_norm (or productive p3cw_eta_root and r249_eval_unit). From the definition of r248CEnergy and the depth-one value of r249NormSq, the eigenvalue of P Q P on u is

    lambda = (q-1)/q^3, q >= 2.

Here q varies over admissible anchor charts of the existing Omega; no preferred arity or small coupling parameter is inserted. G570 provides v=Q u-lambda u with P v=0, <u,v>=0, Qv=(1-lambda)Qu. Hence E(v)=eta=lambda(1-lambda), by self-adjointness, idempotence and the angle pairing. In particular v is nonzero. Put a=2 lambda-1. The actual G564 reversible step T=(2P-I)(2Q-I) satisfies

    T u = a u - 2 v,
    T v = 2 eta u + a v.

Thus the plane is invariant and its Gram matrix is diag(1,eta). The coordinate matrix is [[a,2eta],[-2,a]], of determinant one. It preserves x^2+eta*y^2. This is not a new scalar dynamical model assumed to be the project: these formulas are derived from the actual G570 eigenplane. The separate Python model checks the resulting rational algebra, not the carrier proof. AnglePersistence provides static candidates for the projected step, exact one-step energy split, scale preservation of the angle mode, monitored single step and actual adjacent-arity eigenmode, strict bounds, normalization and scalar formula. The two-dimensional invariant-plane iteration proof and the lifetime bounds below remain mathematical, not kernel-certified.

### Unmonitored reversible history

With x_0=1,y_0=0, the full residual energy after n steps is eta*y_n^2, and x_n^2+eta*y_n^2=1. The same continuants as Phase3_0099.ActionContinuant appear: D_{-1}=0, D_0=1, D_{j+1}=2a D_j-D_{j-1}; then y_n=-2 D_{n-1}, and the escape readout is exactly 4eta D_{n-1}^2. This follows by the determinant-one recurrence (or direct two-step multiplication), not a new Chebyshev library. Since |a|<=1, |x_n|<=1, induction gives |y_n|<=2n and hence

    E(R_a T^n u) <= 4 n^2 eta < 4 n^2/q^2   (n>0).

For n<=q/4 the escape readout is at most 1/4. The occupied region remains at least 3/4 populated. But the vector itself need not stay close: a approaches -1, not +1.

A rational proof of actual later escape is possible, without trig, real-time limits, randomness, or a chosen small parameter. Use sign-adjusted coordinates X_n=(-1)^n x_n and Y_n=(-1)^n y_n. They obey

    X_{n+1}=(1-2lambda)X_n-2eta Y_n,
    Y_{n+1}=2X_n+(1-2lambda)Y_n.

Assume all residual energies up to 8q are <1/2. Initially X=1,Y=0. While eta Y^2<1/2, X^2>1/2. Positivity propagates: c=1-2lambda>0 and c^2=1-4eta>4eta since lambda<=1/8; comparing positive squares gives c X>2eta Y when X>0,Y>=0. Thus X'>0,Y'>=0. Also X>1/2, and (2lambda Y)^2 < 2lambda/(1-lambda) <= 2/7 < (3/4)^2. Therefore Y'-Y=2X-2lambda Y>1/4. On the other hand eta >=7/(16q^2), so eta Y^2<1/2 forces Y<2q. At step 8q the strict growth gives Y>2q, contradiction. The first step reaching residual energy >=1/2 exists, lies above q/4 and at most 8q. Its order is Theta(q), with elementary rational bounds. Recurrence, energy preservation, positivity and exit witness must next be kernel-formalized on the actual G565 iterate. This shows persistence followed by a threshold exit for the named observable, not irreversible escape, an energy barrier, physical decay or selection of a canonical dynamics.

### Repeated monitoring of the same plane

If P is applied after each actual reversible step, P T u=a u. By linearity the retained state after n steps is a^n u, so its energy is a^(2n)=(1-delta)^n with delta=4eta. This is different from E(P T^n u)=1-4eta D_{n-1}^2. Bernoulli gives (1-delta)^n>=1-n delta and (1-delta)^n<=1/(1+n delta) for 0<delta<1. Hence first half-survival is at least q^2/8 and at most q^2 (integer rounding implicit), since 7/(4q^2)<=delta<4/q^2. The monitored lifetime is Theta(q^2), the coherent threshold lifetime Theta(q). The exact reference arithmetic locates both first thresholds; for q=64 they are 26 and 721 steps, respectively. These are counts of different operations, not seconds. This is a Zeno-like comparison, not a proven quantum Zeno effect or detector. Renormalizing each retained state would instead keep the conditional ray unchanged and would discard the weight accounting.

The result links the actual mixed-arity eigenmodes, unitary-compatible reversibility, continuants in the action problem, response weights, controlled observation and the metastability/DRP research question. It is not a proof of spontaneous amplification, a canonical history, an equilibrium state or a physical particle. Distinguish the two timescales, and distinguish occupation persistence from state persistence. In particular the current diagonal G719 wave evolution preserves each depth energy share; do not identify that carrier with G564 without a proven intertwiner.

## D. Improved spectral entropy bound, classical comparison only

Claude identifies the already productive `p3bl_zeta_exact_remainder`. For a compatible normalized spectral weight family p_i, rates lambda_i, and omitted levels n>=N, write r=sum_tail p_i, M_{2,N}=sum_tail p_i lambda_i^2 and Z_N=sum_tail lambda_i^{-2}, counting actual multiplicities. On the nonconstant Haar spectral realization, Z_N=Z_2 q^{-N}, Z_2=q/(q-1)^2. Coarsening the tail to one block loses log-entropy Delta=sum_tail p_i log(r/p_i). Use natural logarithms and the reference weights w_i=lambda_i^{-2}/Z_N. For r>0, the elementary log-sum inequality gives

    Delta <= sum_tail p_i log(Z_N lambda_i^2)
          <= r log(Z_N M_{2,N}/r)
          <= Z_N M_{2,N}-r
          <= Z_N M_2.

The last step uses log x<=x-1; the middle Jensen step can also be omitted for the rational bound. For r=0 the loss is zero. For countably many modes, apply the entropy inequality to finite coarse partitions and pass to the increasing entropy limit; finite second moment bounds the cross-entropy, so the limit is finite. This bound is valid for diagonal/atomized spectral weights with an identified common carrier, not automatically for a regional noncommuting density operator. Since Z_N=q/((q-1)L) <=2/L for L=(q-1)q^N, it is no worse than the previous 2M_2/L+Z_2 M_2/L^2 bound and uses the exact productive tail. It is often still coarse. No M_2 bound has been proved on the actual state carrier; even a unit high mode can have arbitrarily large moment. For base-two entropy divide by ln 2 (or use a certified rational overestimate of 1/ln 2). The scalar reference tests check rational bound parameters, not logarithms or a trace functional in Lean.

## E. Next proof targets and non-goals

1. Host-integrate corrected Phase3_0100; isolate Phase3_0101. Audit actual dependencies, not merely successful elaboration.
2. Formalize the R249/G570 invariant-plane matrix, G565 iteration continuants, rational first-exit witness, and monitored powers. Reuse existing scalar and energy modules.
3. Derive the arbitrary finite response effect family, its approximation error and the actual state transition model; compare to DRP only after nonzero effects and intensity conditions are established.
4. Investigate actual preparation, robustness to perturbations, amplification and storage; test whether global reversible dynamics can support effective irreversible records under justified coarse descriptions. Neither metastability nor algebraic weights alone imply Born frequencies.
5. Keep binary atom and mixed-arity regional classification, compatible complex realization, M_2 moment bounds, exact dyadic time limit, adaptive HS identification, and general Schur obligations active. No physical Hamiltonian, Gibbs/KMS state or tensor decomposition is assumed. The known release census blocker is not discharged.
