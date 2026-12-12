# Phase 3.0082 — Kirchhoff characterisation of existing sector projectors

## Evidence and scope

Host 3.0081 integrated all nine public declarations of 3.0080 and isolated all thirteen declarations of 3.0081 without a patch, with permitted axiom profiles. The 3.0081 sources are configured for integration unchanged. The new module is an isolated static candidate, not an actual new kernel export. No new total projector, arithmetic carrier, completion axiom or physical interpretation is introduced.

## Reuse and candidate theorem

`SectorFlowCharacterization.lean` uses G266 (selected edge cuts), G420 (relative words), G477 (harmonic lift balance), G494 (global Dirichlet lower bound), G534 (mean-square trace residual), G550 (energy exhaustion), G551 (energy equality iff fixed), and R241 (gauge-rebased sector input). The finite bound uses the depth of the existing relative word, rather than a new arbitrary schedule. Given support in the union of the selected cuts, the global named-carrier exhaustion yields convergence of the selected cut energy: every selected edge in a finite exhaustion list is covered by a common cut, while all omitted contributions vanish. This supplies G494's exhaustion premise; no general Rev48 assertion is used. G477 gives selected Kirchhoff balance for the output; the omitted-edge theorem gives support. Conversely use the existing stage output as competitor with the mean-square-null difference, then G494 and G551 yield equality of energies and the fixed point. Idempotence (G552) identifies fixed points with the image. All seven public declarations await host kernel checking. The selected balance is quantified over all Omega nodes; at the sector root the incoming drop vanishes under the support restriction. Omitting that restriction is invalid.

## Mathematical sector kernel decomposition — explicit approximation route

This section is an ordinary real square-summable edge model proof, not a Lean theorem on the actual named carrier. Use a regular selected q-ary sector, q >= 2, and include its incoming root edge. Let H_S be the square-summable space on these edges. A normal at a selected vertex v is -e_in(v) + sum e_out(v,c). Let V be the closure of their finite linear span and F the closed space of conserved flows, including conservation with the incoming root edge. Pairing against each normal is precisely the conservation equation. Let F_0 be the subspace with zero incoming root coordinate. In the model the old projector P has image F_0, by the proposed fixed point characterisation. Let C = -e_in, L the radial variation limit, R = C-L. Its incoming coordinate is -(1-1/q), and its selected shell edge values are -(1-1/q) q^(-d) at target-word depth d >= 1; therefore R is a flow. Its energy is 1-1/q. Every F element is the sum of an F_0 flow and a multiple of R, determined uniquely by its incoming coordinate. R is orthogonal to F_0 since both C and L lie in ker P. Thus F = F_0 orthogonal-sum span(R).

An explicit finite approximation is preferable to a double-orthogonal-complement shortcut. Let X lie in ker P on H_S and be orthogonal to R, so X is orthogonal to F. Truncate X to the incoming edge and selected edges through target depth N, obtaining X_N. Project X_N onto the finite span of normals at depths 0,...,N-1 via the finite Gram system (or reuse NormalGalerkin); write X_N = V_N + W_N. W_N satisfies conservation at all vertices of depths < N. Extend each frontier incoming flow uniformly over q children, recursively. The resulting W_inf belongs to F and agrees with W_N on the cut. For frontier values w_e the exact tail energy is sum(w_e^2)/(q-1), at most E(W_N)/(q-1). Orthogonality to X and the finite normal span gives

    E(W_N) = <X_N,W_N> = -<X-X_N,W_inf-W_N>.

Cauchy-Schwarz, with the displayed bound, yields

    E(W_N) <= E(X-X_N)/(q-1).
    E(X-V_N) = E(X-X_N)+E(W_N) <= q/(q-1) E(X-X_N).

The inequality includes the zero-residual case without division by E(W_N). Hence V_N converges to X. For the finite spans, real coefficients can be approximated rationally with explicit error using the finite list of normals and their squared norms q+1. Therefore in this regular model, within ker P restricted to the sector plus incoming edge, V has codimension one and the orthogonal complement is span(R). Other edges contribute a separate support complement in the classical square-summable model. This does not claim codimension one in the entire Omega carrier. On the named Lean carrier it remains necessary to construct the support truncations, represented uniform-flow extensions, finite Galerkin witnesses and explicit rational coefficient approximants/moduli. Propositional convergence or a classical double-perpendicular theorem alone does not establish a sequence of rational moves. Search and reuse existing G560/G591 and Phase3_0071/0072 before writing such code.

## Cross-sector root projection and Gram information

Inside a regular t-ary sector B (t>=2), for any subset A of the first-level labels let f_i = 1_A(i)-|A|/t. The root normal N_A has incoming value -1 and outgoing indicator values. The zero-root-incoming conserved flow with first-level values (1-1/t) f_i and uniform splitting below is the projection onto F_0: for every Y in F_0, the sum of Y over descendants of each first edge is its first-edge value by conservation; pairing with the uniform flow sums the geometric series and reproduces <N_A,Y>. The candidate is square-summable and conserved. Thus its energy is (1-1/t)|A|(t-|A|)/t. For another subset D the exact cross pairing is

    <P_B N_A,P_B N_D> = (1-1/t)(|A intersection D|-|A||D|/t).

This extends the earlier single cross-energy calculation and describes which overlap information survives in the root-mode projection. The cases A empty/full give zero; disjoint nonempty proper sets yield negative pairings. Actual named-carrier realisation of the explicit uniform root modes, trace normalisation, arbitrary relabellings and proof of this formula in Lean remain open. No new claim of physical significance.

## Consolidation

`REFACTOR_CANDIDATE.patch` is a staged, unapplied candidate replacing five old proof bodies by calls to the host-checked generic `p3ce_best_*` lemmas. All public declaration headers are unchanged. Apply only in a separate host worktree after ordinary integration, check affected reverse import closure and axiom profiles, then export replacement T/V edges and refresh source hashes and anchors under an explicit graph replacement protocol. The append-only evidence chain must not be retroactively rewritten. This decision avoids presenting unverified modifications as host-confirmed. No historical source files were altered.

## Limits

The seven new public declarations have not been kernel-checked locally. The model tests are exact rational assertions, not a kernel proof or a completeness theorem. The general Rev48 question, arbitrary labelled sector transfers, the full named-carrier kernel decomposition and global/bilateral T19 remain open. Earlier degenerations and the research gate remain unchanged.
