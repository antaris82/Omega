# Phase 3.0080 — Directed variational approximation

## Evidence and scope

Host 3.0079 integrated the 15 public declarations of Phase3_0078, without axiom-profile changes. Its eight Phase3_0079 declarations passed isolation after three line-preserving tactic corrections. All eight use only `propext` and `Quot.sound`. The patch and guarded substitution were applied to the documentation-expanded parent; the source and registry hashes agree with the host's expected post-patch hashes. The manifest is regenerated after the merge; the host patch's manifest hunks were applied with fuzz because the parent includes the later documentation revision. All 1,892 baseline module hashes and 94 retained host-log hashes were checked. The actual host graph delta is N15/T375/V868; the scoped premise export contains 24 theorems and 104 binders. No new local Lean test is claimed.

## Directed minimisation, without assuming total projectors

Use the actual named energy carrier H, canonical adjacent selected lists A and B, A properly contained in B, q=|A|>=2, t=q+1, r=1/q, s=1/t, C the negative incoming edge unit, L=L_A, M=L_B. V_A and V_B here denote exactly the witnessed sequential classes `P3ccSectorClosure`, not an asserted unrestricted topological closure. The existing p3cc cross pairing gives E(L,M)=s, and p3cb gives E(L,L)=r and E(M,M)=s. The two residuals C-L and C-M are both orthogonal to V_B (p3cc and p3cb respectively). Therefore L-M is orthogonal to V_B. For each Y in V_B,

    E(L-Y,L-Y) = (r-s) + E(M-Y,M-Y).

M belongs to V_B; nonnegativity and definiteness give the minimum and uniqueness. No total map, linearity or idempotence assumption is needed. The statement is not empty. In particular M itself is a witness; the result does not imply V_A is contained in V_B.

In the reverse direction choose c=q*s=s/r and U=cL. Rationally scale every amount in an explicit approximating move list, retaining vertices, markings and duplicate-freeness. Since 0<c<1, squared distance scales by c^2<=1 and the original strong convergence modulus suffices. Thus U is in V_A. E(M-U,L)=s-cr=0. Consequently,

    E(M-L,M-L) = E(M-U,M-U) + (1-c)^2 r
                = E(M-U,M-U) + s^2 r.

The last identity uses t=q+1. Positivity is strict, so L cannot minimise the reverse problem. For any strict nested pair in the conventional model the gap is (r-s)^2/r; the nine Lean candidates use the actual adjacent canonical sectors only. The new proof does not identify a total projection map or establish an unconditional operator commutator. It exhibits a directional difference in concrete minimisation problems. Noncommuting projections are generic; the precise energy relationships on the actual carrier are the mathematical content.

## Stronger mathematical result in the conventional nested-sector model

The reverse line witness is NOT the full reverse minimiser. On the regular A tree define Z to be the restriction of the B radial edge field M to the A edge carrier (common incoming edge included), zero elsewhere. Its values are -s on the incoming edge and s^m(1-s) on each A edge of level m>=1. They are exactly the gradient of the A-selected profile f(w)=s^(depth(w)+1), with the usual constant extension on unselected branches. This potential is square summable in the ordinary selected vertex model because z=q*s^2<1. The gradient map is bounded; truncating f by depth gives finite selected variations converging strongly to Z. Thus Z lies in the ordinary closed A variation space. M-Z vanishes on the whole A carrier, so it is orthogonal to every A variation and their closure. Hence Z is the unique full reverse best approximant in this model.

    E(Z)=s^2+(1-s)^2*z/(1-z),
    E(M-Z)=s-E(Z),
    E(Z)-s^2/r=s^2*(1-q*s)^2/(1-z)>0.

The last positive quantity is the additional improvement beyond the line fit. With the profile truncated at potential depth H, the exact squared gradient error to Z is

    s^2*z^(H+1)+(1-s)^2*z^(H+2)/(1-z).

The formula follows by separating the first cut layer from the infinite geometric tail. This provides a concrete route to the internal named carrier without assuming general Hilbert completeness: reuse the existing radial moves and their finite energy accounting for a profile with decay s rather than 1/q; construct a rational Cauchy modulus, identify the coordinates, prove support orthogonality. This transfer is not formalised here. For arbitrary nonnested sets the coordinate restriction need not itself be a full-marking gradient; do not extend the nested argument silently.

## Validation and preservation

The host's consistent prefix-rewrite counterexample exposes a real weakness in the previous snapshot-only policy. The standard chain validator, Phase-II source manifest check and consolidation check are restored to CLEAN_VERIFY; no old Lean build, deep cold-archive replay or historic full release is required. The original R21 contract is restored with its frozen SHA-256; the English translation is a separate document. The original historical 3.0078 research report and long clean README are retained as archival documents, alongside the current English reader texts. The later provenance revision (public chronological anchor, primitive/effective distinction and information reconstruction) is preserved. Historical statements are not promoted to current mathematical findings. See VALIDATION_POLICY.md.

New exact rational tests cover the directed gap, full reverse fit and truncation in the conventional model, and nonradial finite variations. The prior 3.0079 EXACT_CHECK is reproduced byte-for-byte. The general arbitrary-label cross pairing, actual-carrier full reverse fit, full projectors, bilateral/global T19, Rev48 general, N6 literal k=0, B4, Sigma1, SequenceLifting and Fan remain open. No new mathematical research-thread identity or hypothetical physics is asserted.
