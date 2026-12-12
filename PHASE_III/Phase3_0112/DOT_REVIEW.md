# CNNA 3.0111 independent review: disjoint residual cells and reversible response coupling

## Scope

This is a detached review of the unmodified CNNA 3.0111 source. It uses the actual named response-energy carrier, with R252 rebase identifying named gauges. Rational rank normalization does not require the existence of square roots in the definitional state carrier. Below, unit-vector notation is convenient for the energy calculation; equivalently, all three residual vectors are used unnormalized with the common positive rational norm squared. The archive is a review kit, not a replacement project or production integration.

The previous two-line construction preserves the span of *overlapping* nested residuals, but its two original readouts are not disjoint: their projectors have a nonzero commutator. The new construction gives two orthogonal residual records in literally disjoint forward cones, a nonzero tunably small cross-coupling, and exact confinement at each allowed generated reflection. A local primitive alphabet can be added if the state cells are enlarged to two-dimensional sectors. We do not show that the nonlocal bridge is a word in the primitive sector reflections.

## 1. Carrier and geometric placement

Write p for the actual base arity and f for the strictly larger actual partner, p >= 2. At a local root z choose a p-child e, its depth-one partner cut Q, and the p-sector P at z. Let u be the unit-balanced R249 evaluation vector at z in direction e. R249 and 3.0111 RankTransport give Pi = Qu and P Pi = lambda u, with

    lambda = C = (p-1)(f-p)/(p^2(f-1)) in (0,1).
    xi = Pi - P Pi,                  ||xi||^2 = C(1-C).

The depth-one residual nonzero witness and the rational inverse use the named coefficients. The pre-sandwich rank expression for u comes from the adjacent-arity angle (p,p+1), not from an imposed outer product. After the Q and I-P sandwiches, scaling by 1/[C(1-C)] is an actual response expression for the orthogonal line projector of xi. No projection is performed as a state reset.

A cone of arity f at z contains P, Q and both generators of the adjacent-arity evaluation rank expression. Thus the residual vector is fixed by that cone's projector, and the normalized line projector belongs to its regional algebra. These are separate locality statements. For two roots with disjoint ordinary forward cones, their corresponding anchored sector ranges are orthogonal by G558/G705 and G730. All their regional response operators commute; each geometric cone projection reduces the combined regional algebra. This is independence as orthogonality and independent restricted action, not a tensor factorization or statistical independence.

Use an arbitrary reference root o, a first p-child c and any p-valid intermediate path t. Pick two distinct admissible children i,j of the node reached after c,t. Their roots are z_A=(c,t,i), z_B=(c,t,j) in forward order. Pick the same next p-child e at both roots. Let a,b be their unit residuals and m the unit depth-one residual at o for cut c, always rebased to one gauge. The two far roots are at distance s=2+length(t) from o. For the near/far pairing the extension after the near cut is (t,i,e) or (t,j,e), also of length s. In the actual reversed word convention this is e::i::t or e::j::t. The compression at each far root is below the base cone at o. The same positive norm squared and the aligned R249/R252 identity give

    <a,b>=0,              <m,a>=<m,b>=h=p^(-s).

The analytic placement is possible for arbitrary s >= 2 for each admissible pair p < f. It does not choose one axis on the entire carrier. The factor h measures depth from the common response construction, not mutual cone distance alone: in the sibling placement the two roots remain at distance 2 as s grows. Alternatively, split immediately after c and follow any two p-valid paths of equal length s-2 inside the disjoint child cones. Their mutual root distance is then 2(s-1), while both overlaps are still p^(-s); the same bridge estimates apply. Thus one can obtain spatially distant cells without equating graph distance with the actual response coefficient. The three-vector Gram matrix has determinant 1-2h^2 > 0. The independent Python check uses this rational Gram matrix, not a truncated primitive energy measurement.

## 2. A derived weak bridge on two exactly disjoint records

Let A,B,M be the normalized response-algebra line projectors of a,b,m; E=A+B. Define R_X=2X-I for an orthogonal projector X and set F=E R_M. With r=2h^2 and q=1-r:

    v=F a= -q a + r b,
    D=q^2+r^2,
    V=D^(-1) F A F*,
    W=R_V R_A.

All coefficients of the response expression, including D^(-1), are rational on the named carrier. V is the orthogonal line projector of v. The two *generated* reflections separately preserve E and its orthogonal complement. Here the compression E appears inside the construction of a selfadjoint operator, not as an intermediate physical measurement or state reset; the actual allowed factors in W are R_V and R_A. No nonzero exterior occupation occurs after either factor. V uses the common mediator algebra and need not belong to one of the two disconnected local algebras. Neither factor is the identity; they are not mutual inverses.

In the ordered (a,b) basis, W has diagonal (q^2-r^2)/D and off-diagonal entries plus/minus 2qr/D. Write phi=2 arctan(r/q). Starting in a, the b weight after n words is sin^2(n phi); it is unchanged by the next initial factor R_A. Since h<=1/4,

    (7/2)h^2 <= sin(phi) <= (32/7)h^2,
    b weight <= min(1,(32/7)^2 n^2 p^(-4s)).

The elementary proof of the n-fold bound uses |sin(n phi)| <= n |sin(phi)|. For the nearest integer to pi/(2 phi), the b weight is at least cos^2(phi/2) = q^2/D >= 49/50. The number of words for this near-transfer scales as p^(2s), with s freely increasing. This scaling concerns counted word steps, not physical time or a dissipative lifetime. Example p=2, s=2: one-word transferred weight 49/625 and six-word transferred weight > 98 percent (exact rationals). No empty or cancelling words create the large count. In fact 2 cos(phi) is rational in [48/25,2), hence nonintegral; a finite-order rotation would make this trace a rational algebraic integer, hence an integer. Reversibility still gives returns and nothing here gives irreversible relaxation.

For local dynamics in the same model use W_A=span(u_A,xi_A) and W_B=span(u_B,xi_B). The local primitive P_i,Q_i preserve W_i and annihilate the other cell's vectors as projectors. Their reflections preserve W_A and W_B separately; the generated bridge also preserves W_A+W_B, acting on the two residual lines and as identity on the two u lines at complete bridge steps (each factor acts as minus identity on those u lines). This gives a four-dimensional same-carrier alphabet with independent internal dynamics and controlled inter-cell coupling. No other letters are included in this assertion. The larger union of the two entire f-cone ranges is also preserved by all generated regional steps in either cone and by the bridge, with the same cross-block norm bound. This stronger support statement does not assert preservation of the four-dimensional truncation for all regional words. The internal transition weight of a local primitive Q_i reflection from the normalized residual to u_i is 4 lambda(1-lambda)>0, fixed at given p,f while the inter-cell transition is of order p^(-4s). It is coherent internal motion, not fast relaxation. For a history with any number of these local letters and N complete bridge steps, the off-diagonal block across cells has norm at most N sin(phi): replace each bridge with its diagonal blocks, a contraction, then telescope; each complete-cut difference has norm sin(phi). The initial factor R_A of an unfinished bridge is exactly block-diagonal, so the same bound holds at that intermediate generated prefix. For a chosen alphabet this gives an error budget that counts the coupling events without interpreting them as physical events.

## 3. Why the slow regime is not universal or dynamically selected

Three independent obstructions:

1. By the 3.0100 global scalar commutant and the 3.0111 invariant-readout argument, an orthogonal readout subspace invariant under every primitive sector projection (equivalently all their reflections) is trivial. This is a statement on the named carrier and the appropriate compatible representation, not an assumption of split tensor subsystems.
2. There is also a quantitative primitive witness for this specific construction: Q_A xi_A=(1-lambda)Pi_A, so

       R_QA xi_A=(1-2lambda)xi_A+2lambda(1-lambda)u_A.

   The u_A component is orthogonal to E, hence the lost two-record weight is exactly 4 lambda(1-lambda), independent of s. Binary/ternary gives 7/16 in one elementary reflection, even arbitrarily far apart. This is loss out of the two *record lines*, not out of the disjoint four-dimensional state cells. It does not say all primitive words must fail.
3. The unrestricted generated algebra is much larger than the chosen reversible alphabet. The same data yield exact matrix units: h^(-2) B M A=|b><a| and its adjoint. Consequently the supported swap

       S=(I-E)+h^(-2)(B M A+A M B)

   is a single exact selfadjoint unitary expression that exchanges the records with no exterior leakage. Thus tiny Gram overlap is not an upper bound on transfer for arbitrary allowed algebra expressions; the rational rescaling cancels it. The weak bridge above retains geometric suppression deliberately. A notion of cost, restricted syntax, or a derived evolution/selection principle is needed before distance can imply a physical barrier.

The protected sector W_A+W_B cannot attract energy from its reducing complement under the specified reversible alphabet. This result proves stable identifiable components *when present* and a possible controlled mode conversion, not spontaneous formation or metastability in the sense of relaxation followed by rare escape. A primitive implementation would require an explicit finite word and uniform prefix control; a claim of formation would require an intrinsic mechanism selecting the dynamics or a derived effective readout and a controlled feedback estimate. No Born law, particle identity, environment reset or time law is assumed.

## Evidence and reproduction

- Input: CNNA 3.0111 full source archive, SHA-256 08cd6d8b2d7d44a50b626721b8eda0dea8ae0aed4e680966f1a945ea15574452.
- `verify.sh /path/to/CNNA_Phase_3.0111` uses Lean 4.35.0 already on PATH and builds targeted imports, then checks the 3.0111 detached source candidates and the new detached certificate. It does not perform or claim a full configured build.
- A targeted build completed with 965 jobs. All 31 supplied 3.0111 candidates and all 20 detached declarations passed the isolated Lean check; the resulting axiom reports contain only propext and Quot.sound. `ResidualCells.lean` checks the indicated carrier ingredients. The analytic lifetime and complete local/bridge alphabet theorem above should not be read as a single Lean theorem. See logs for actual checked declarations and axioms.
- `check_cells.py` reproduces 6,702 exact rational assertions, covering projection multiplication, swap, arithmetic, exterior preservation, primitive counterexample and representative discrete horizons. This is not a numerical fit, nor does the finite test establish universal statement by itself.
