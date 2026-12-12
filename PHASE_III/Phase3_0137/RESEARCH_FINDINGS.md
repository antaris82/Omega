# CNNA — Dual composition, rational metric obstruction and branching resolution

## Scope and evidence

This research staging is based on the unchanged canonical Phase 3.0136 source tree in the Octonion Independence review, SHA-256 `6dffc8a85de80766b9d12bbdd89e6e703f9119abe44d0940b52a269660ed6e4f`. The 3.0136 host baseline is `d45b399143c819aebb5d56e140284a4d01c10be32c739ae1897e3b4b316b88b6`. All 2,114 registered baseline source hashes match. The supplied host evidence and earlier reviews are retained unchanged. This package prepares external integration of the twelve host-confirmed 3.0136 targets and stages sixteen new theorem candidates. No local Lean executable was available, so no new kernel or axiom verdict is claimed. The canonical registry and historical graph have not been promoted. PREPARE.log records an actual successful static preparation of 2,116 registered modules; it is not a build verdict. The canonical gate remains NOT_READY with the previously reported blocker.

## 1. Rational norm obstruction without Pfister theory

Dot's rational norm note gives the decisive elementary proof. Let G be the positive rational Gram matrix of a unital composition norm in dimension d divisible by four; assume the norm of the unit is one. For nonzero x orthogonal to the unit, polarization of norm multiplicativity along 1+tx gives GL_x + L_x^T G=0. Multiplicativity gives L_x^T G L_x=N(x)G. The nonsingular rational alternating form GL_x has determinant a rational square (reduce by rational congruence to two-by-two skew blocks). Since det G>0, det L_x>0, and the second identity yields det L_x=N(x)^(d/2), itself a rational square. Therefore det G is a rational square. This proof applies to both quaternion and octonion dimensions, independent of any label symmetry or classification of composition algebras.

Use the actual block pairing r249_block_pair_same: g_resp=(q-1)/q times the counting pairing, while g_boundary=1/q times it. In the difference basis the transverse counting Gram matrix is I+11^T of determinant q. With an orthogonal longitudinal unit of norm one, determinant square classes are:

| q | Counting | Response | Boundary |
|---|---|---|---|
|4|1|3|1|
|8|2|7|1|

The raw harmonic norm obstructs even a rational quaternion composition in this specified q=4 augmentation. This does not contradict Quat.qnorm_qmul: gT in TransverseQuaternion is the unscaled coordinate dot product, not the harmonic Response pairing. The conclusion depends on the specified orthogonal unit and the actual rational form; a different longitudinal metric, a different unit, or a real extension is not excluded. Dot's sufficiency for q=8 follows by the rational normalization of the Walsh basis exactly when 8t is a rational square. The same method applies at q=4 (4t square) with its existing Hadamard basis. At q=8 the actual harmonic metric requires a square root of seven; the unscaled edge metric requires a square root of two. These are pairing statements, not particle interpretations.

## 2. A quaternion subalgebra in the existing Zorn model

Actual source anchors: LocalStar.ZornCoord.zmulG, normG; ZornCarrier.toZ8/ofZ8 and their inverse theorems; ZornProduct.toZ8_zmul; ZornCarrier.normZ_coord; Quat.toH_qmul, qnorm_normH, ofH_toH, toH_injective, qnorm_qmul in TransverseQuaternion. A corpus search of Lean sources for products connecting hmulS and zmulG and for Cayley-Dickson declarations found no existing bridge with this specification. Existing zorn_vs_quaternion contrasts the products, rather than embedding them.

In standard Z8 coordinates let i(h)=(a,-x,x,a) for Hamilton coordinates h=(a,x) using the positive cross-product orientation hmulS 1. Direct substitution yields i(hk)=i(h)i(k), normG(i(h))=normH(h). Injection follows from the a and lower vector slots. The actual existing quaternion multiplication qmul (-1) is transported via Quat.toH and then ofZ8. This yields a norm-preserving injective algebra map on the existing rational carriers. The opposite orientation is related through the existing quaternion conjugate coordinate isomorphism. The new Lean module stages these identities using the existing PolyId certificates, not a second arithmetic library.

Let ell=(1,0,0,-1). Then ell^2=1, N(ell)=-1. The doubled coordinate map F(h,k)=i(h)+i(k)ell has coordinates (a+b,-x+y,x+y,a-b). It is invertible by rational halving, and direct substitution gives

    F(h,k) F(u,v) = F(hu + conjugate(v) k, vh + k conjugate(u)).
    N(F(h,k)) = N_H(h)-N_H(k).

Thus the existing split Zorn product is exactly the positive-parameter Cayley-Dickson doubling of the existing Hamilton coordinate algebra. This is a coordinate product result; no physical doubling parameter is selected. The compact product has the opposite sign. The split sign is already fixed by the given Zorn product, not an unknown parameter within that product.

## 3. The natural metric graph is not the coordinate embedding

In the intrinsic Zorn difference frame fT and its dual, the standard coordinate dot product is not the actual transverse counting metric. For a symmetric nonsingular B consider the graph (a,x,-Bx,a). The product stays in this graph iff det B=1: the lower cross term must equal B(Bx cross By)=det B (x cross y). The latter identity follows by the alternating determinant rule. The graph norm is a^2+x^T B x. The existing actual counting Gram matrix is I+11^T, det=4 (Quat.fT_gram_det). Its natural flat map therefore fails to give a quaternion subalgebra, even after any positive rational scalar rescaling: det(tG_T)=4t^3=1 would require v_2(t)=-2/3. The coordinate embedding in section 2 uses the existing orthonormal Hamilton coordinates to transfer to the standard Zorn difference-frame coordinates, not the identity on the original transverse vector. It is an algebraic isometry but does not prove a distinguished physical carrier map. The explicit product of the first two graph basis vectors gives a counterexample to graph closure, recorded in EXACT_CHECK.log.

## 4. A six-dimensional common derivation sector

On the doubled quaternion comparison carrier the two norms are N_+=N_H(h)+N_H(k) and N_-=N_H(h)-N_H(k). Any linear map preserving both preserves each block norm, hence both summands. A generator skew for both commutes with J=diag(I,-I). This is an obstruction to cross-block mixing while preserving both forms, not an obstruction to the full split dynamics.

Use existing coordinate formulas derivG, dNuG, dBeG and their complete trace-free decomposition in ZornDerivationCompleteness. Apply D_M+D_nu+D_beta to (a,-x,x,a). Its scalar slots are (nu+beta).x and -(nu+beta).x; the sum of its upper and lower vector slots is -(M+M^T)x+(nu+beta) cross x. Therefore preservation of the specified embedded quaternion subalgebra is equivalent to M^T=-M and beta=-nu in these standard coordinate/dual frames. The split norm is invariant under Zorn derivations, which also follows by direct polarization of the formulas. Preservation of the quaternion subspace then implies preservation of its split-orthogonal complement and hence of N_+. There are 3+3=6 independent parameters. The other eight complementary directions in the split derivation algebra do not satisfy these joint conditions. The dimension is a statement about this chosen embedding and these norm forms, not about a distinguished physical symmetry.

A shared automorphism family for both doubling signs is (h,k) -> (p h p^-1, r k p^-1) for unit quaternions p,r. Substitution in the Cayley-Dickson product gives the same formula for either sign. Exact checks use rational unit quaternions and all basis pairs. Such common dynamics alone cannot decide the real form. A candidate actual interaction must be compared on the same carrier map, including the paired countercouplings, rather than just matched by dimension. Existing blockZ_not_derivation and longitudinal_obstruction prohibit the naive cotangent lift with a nonzero longitudinal coupling; derivNu and derivBe supply the possible corrected structures but do not select an interaction.

## 5. Pairing selection requires different spectral rates

On the finite mean-free boundary Haar span, g_resp(x,y)=g_boundary(x,Lambda y). For an invertible boundary isometry U preserving the relevant domain, preservation of the Response form is equivalent to U^-1 Lambda U=Lambda. On one Haar level both pairings are proportional, so an energy-preserving transformation on that level cannot discriminate them. For two Response-orthonormal modes of rates lambda and mu a rotation Ux=cx+sy, c^2+s^2=1, changes the boundary norm squared by s^2(1/mu-1/lambda). This analytic identity motivates the next actual coupled-elimination test across different rates. No identification of Dot's edge-plane coupling with this boundary two-mode rotation is asserted. It must be verified via the real carrier maps.

## 6. Cuntz scope and finite kernel candidates

The rooted theorem levelSum_ne_id is a rooted vacuum-defect statement. It is not evidence for the rootless sum. On the full global countably labelled energy carrier, a finite family of child ranges cannot resolve identity; every omitted label gives an orthogonal edge unit. On the selected q-edge carrier (all path labels and the final edge label selected) the parent/child inverse identities give an exhaustive finite label partition analytically. This is the carrier for a finite Cuntz sum, not the harmonic subspace K_q. Individual child isometries need not preserve K_q. On the full carrier the appropriate countable sum is a strong-limit claim, not a norm-convergent finite identity.

The new BranchingResolution module stages an actual finite backward-coordinate formula using p3eo_finite_adjoint and then a coordinate sifting identity using the existing SComplex.sumRL_pt_mem and the parent/child inverse. This is only the coordinate/finite-span step. It does not construct globally defined bounded operators on the constructive completion; their well-definedness, continuity, adjoints, and full resolution still need formal proofs. The earlier no-lower-bounded-number-operator and rootless KMS conclusions remain analytic, conditional on the actual Cuntz relations. The analytic Toeplitz-Cuntz phase transition is a literature result; the project-specific spectral identification is the contribution. The earlier temperature and ground-level multiplicity corrections are retained.

## 7. Marked field data and interaction tests

Claude's exact orbit scan gives 240 form lines on the bare eight-label set, organized as 30 affine F2^3 structures times 8 Singer classes. These are affine structures, not additive group laws with a designated zero. The line does not select an origin or a multiplicative unit: its stabilizer contains all translations. It encodes the relevant affine/Singer data up to stabilizer, not a uniquely marked field with named zero and one. The compact structure still has an extra premise. The seven quaternion quotient subalgebras depend on that premise.

The proposed interaction contrast Delta=omega_coupled(P_A P_B)-omega_reference(P_A P_B) is not sufficient in general. For orthogonal projections P_A,P_B with P_A P_B=0 it vanishes in every state, even in the presence of coupling. For noncommuting projections the product is not generally self-adjoint. Use a fixed preparation and observable, or a symmetrized connected covariance if the objective is excess correlations (subtract the changed marginals), and compare the actual transition P_B U P_A or a return kernel for dynamical transfer. Baseline nonfreeness is structural, not proof of interaction. None of these diagnostics assumes a particle ontology.

## 8. Formalization and evidence status

New detached candidates (16 named targets): ZornQuaternion (8), TwoNonSquare (4), BranchingResolution (4). TwoNonSquare reuses FiveSq.z_parity, z_even_ne_odd, id_d5, absN_double, id_q1, denominator clearing and bounded descent; it does not import Pfister theory or add axioms. The determinant argument, metric graph classification, common derivation sector and spectral-rate comparison remain analytic. The conditional rational norm obstructions for 3 and 7 are not yet formalized. The exact calculations are finite rational/integer tests, not Lean kernel validation.

Static preparation: external worktree, all existing source hashes preserved; two 3.0136 modules registered, three new modules detached. The prior 3.0135 integration is reconstructed in the worktree using the existing prepare_0136.py, matched exactly to the current host baseline before proceeding. No changes to the immutable canonical tree. The new host runner exports actual premises/graph for the two confirmed modules and audits the sixteen isolated candidates. The canonical knowledge merge, new registry bindings, full regression suite and local kernel build are pending. The two existing duplicate theorem aliases are recorded in KNOWLEDGE_NOTES.json, not falsely marked as merged. This staging does not close the existing gate.

Run from the extraction parent:

    bash RESEARCH_REVIEW_DUAL_COMPOSITION/host_run.sh /tmp/CNNA_3_0137_Integration /tmp/CNNA_3_0137_HOSTLOGS --copy-cache

Use fresh external paths. For exact arithmetic checks alone, run `python3 -I RESEARCH_REVIEW_DUAL_COMPOSITION/EXACT_CHECK.py`.
