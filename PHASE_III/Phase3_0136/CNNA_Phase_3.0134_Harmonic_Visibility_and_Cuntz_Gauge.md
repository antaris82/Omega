# CNNA 3.0134: harmonic visibility and the child gauge on the same Response carrier

**Status:** independent analytic continuation of the DirectedBranching research review, in the compatible complex Hilbert realization of the named Ω Response energy. No Lean additions. Fix physical arity q≥2 (project arity index q−2), not as a physical selection.

## Two different spaces, with an explicit projector between them

Let H_q be the closed span of actual unit Response edges whose complete past label chain is in {0,...,q−1}. The vectors in this span are square-summable in actual energy edge coordinates; this is the orthonormality and density of r163EdgeUnit, not an identification of the response with another graph metric. Let P(z,q) be the actual q-ary spine cut at mark z and M_q its strong limit as the mark tends into the past. Regard M_q as a projection on H_q, extended by zero to its ambient orthogonal complement if necessary.

Let S_c be the actual edge-append isometries of DirectedBranching, restricted to H_q, and define V=q^(−1/2) Σ_c S_c. The Cuntz relations give V*V=I. For an edge e into node v, the e-coordinate of V*x is q^(−1/2) times the sum of the outgoing coordinates at v. Therefore the subspace K_q of square-summable flows satisfying incoming = sum of outgoing at every selected node is exactly ker(V*−aI), a=q^(−1/2).

**Claim: ran(M_q)=K_q.** Every actual q-Haar block is supported on its selected descendant edges. In each first branch its drops at successive depths have the same first-branch amplitude and ratio 1/q; the root amplitudes sum to zero. This follows from r228_blockLift, omegaShiftedHaarMode_selected_drop, and its exterior and level-drop formulas. Such blocks satisfy conservation at the root and every descendant, so by block density each P(z,q)H lies in K_q. This is a closed constraint in the energy topology.

Conversely, if x∈K_q is orthogonal to the range of M_q, it is orthogonal to the balanced Haar contrasts at every selected node v: each v is reached from a sufficiently early spine mark using the q-labels, and those blocks belong to the corresponding actual sector. In a first branch c, conservation implies that the sum of the fluxes on every deeper cross-section equals the first outgoing coordinate x(v,c). The pairing with a balanced Haar block thus equals a fixed nonzero geometric factor times Σ_c conjugate(A_c)x(v,c) (up to the common drop sign convention). The passage to the infinite series is justified by square summability of the block and x. Orthogonality to all balanced amplitudes forces the outgoing coordinates at v to be equal, hence each is 1/q of the incoming coordinate. Iterating toward the past would make the incoming coordinate grow by q every step unless it is zero, contrary to square summability. Thus x=0, proving equality. In particular H_q and ran(M_q) are not equal: a unit edge violates conservation.

## Exact norm formula and KMS weight

Write D=I−VV*. For any |a|<1 let J_a=sqrt(1−|a|²) Σ_(k≥0) a^k V^k D, viewed as an isometry from ran(D) onto ker(V*−aI). Orthogonality of V^k ran(D) proves the isometry. Surjectivity follows either from the Wold decomposition or by iterating x=D x+V V*x, whose remainder on the eigenspace decays as |a|^k. Thus M_q=J_a J_a*, and in particular M_q is in the norm-closed Cuntz algebra on H_q, despite being obtained originally as a strong limit of Response cuts:
     
    M_q = (1−a²)(I−aV)^(-1) D (I−aV*)^(-1),     a=1/sqrt(q).

For the height gauge alpha_t(V)=e^(it)V, alpha_t(M_q) projects onto ker(V*−e^(it)a I). It is not M_q unless e^(it)=1. In fact J_a*J_b on the defect space is multiplication by sqrt((1−|a|²)(1−|b|²))/(1−conjugate(a)b), and the identical two-line angle on each defect fiber gives
     
    ||alpha_t(M_q)−M_q|| = |a(1−e^(it))| / |1−a² e^(it)|.
     
The distinct eigenspaces have zero intersection, so the concrete height implementation cannot fix any nonzero q-ary cut: its original range lies in K_q, while its image lies in the twisted K_q. This does not exclude other dynamics or settle invariance of the full combined norm algebra.

Let phi be the finite-q Cuntz gauge-KMS state at β=log q. Its gauge invariance kills unequal indices in the norm-convergent double series for M_q. KMS gives phi(V^k D V*^k)=q^(−k)phi(D), with phi(D)=1−1/q. Hence
     
    phi(M_q) = (1−1/q)^2 / (1−1/q²) = (q−1)/(q+1).

This is a norm-algebra state weight on an identified harmonic projection in H_q. It is not a click probability, a normal response density matrix, a physical temperature, or a claim that the singular KMS state commutes with the original strong limit of regional cuts. The next test is whether individual P(z,q) belong to a gauge-invariant combined norm algebra and whether their weights are forced in extensions of the abstract state.
