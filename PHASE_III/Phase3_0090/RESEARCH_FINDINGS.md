# Certified discrepancy as the discrete–continuum interface

Status: mathematical derivation and static Lean candidates; no new local Lean executable or kernel check. Host 3.0089 integrated 3.0088 (34 public declarations) and isolated 3.0089 (48 declarations after two deprecation replacements). The host patch and registry substitution were applied. The actual host graph append is N34/T698/V1583; no candidate dependencies are included. E1/E2 are closed in isolation on the stated canonical selected-sector carrier and await productive integration. No physical or smooth manifold claim.

## Error is the interface, not an additional geometric object

Distinguish the exact defect vector, its nonnegative energy, its certified upper bound, and the algorithmic modulus. The bound is not generally equal to the defect. Let W_A be the actual ambient variation projection, Q_N the finite Galerkin projector, M_A the mask, P_A the existing reminimization projector, and B_A the radial projection. The sector is fixed, q>=2. The source-independent operator-norm approximation does not follow from pointwise convergence. Explicit modulus extraction still requires supplied named data. The local sector estimate is not a theorem about a general continuous space.

The host-confirmed `p3cm_galerkin_variation` and `p3cm_galerkin_mask` give Q_N W_A = Q_N. Both projectors are self-adjoint, so W_A Q_N = Q_N by pair extensionality, without classical choice. Reuse `p3b_projection_error_split` (Phase3_0002.Approximation) with R=W_A, A=Q_N X, B=X. The resulting exact energy identity is

    E(X-Q_N X) = E(W_A X-Q_N X) + E(X-W_A X).

The first term decreases to zero as N increases (pointwise), with the host-confirmed estimate from `p3cm_ambient_galerkin_bound`; the second may be nonzero and is a structural residual relative to the selected variation space. The sum is not generally a pure resolution error. The bound is sharp in the regular model (host analytic witness), not yet a Lean theorem. A structural projection residual does not disappear merely because a classical extension exists.

The four-term vector decomposition is X=(X-M_A X)+W_A X+B_A M_A X+P_A M_A X. The old `p3cl_sector_decomposition` and its orthogonality are applied to M_A X; the external residual is orthogonal to every supported vector via self-adjointness and the mask fixed-point law. The ErrorDecomposition candidate module states six small consequences, not a new Hilbert library. Energy additivity follows from the six pairwise orthogonalities; an explicit four-energy corollary can be obtained from the existing sum laws if needed.

## Comparison contract

For independently constructed bottom-up and top-down descriptions compare actual observations on a common identified carrier and common norm. If x,y have finite approximants a_N,b_N in that carrier and norm errors <= e_N,f_N, then ||x-y|| <= e_N+||a_N-b_N||+f_N. Equality of finite data and vanishing moduli gives equality on this carrier, not equivalence of unexamined structures. In squared energy the corresponding three-term bound has factor 3 by the elementary squared triangle estimate. Do not equate loss, entropy, probabilities or physical uncertainties without further structure. No global modulus or smooth geometry is assumed.

## Restricted Hurwitz comparison (E5)

Independent finite series specification: S_{b,N}=sum_{i<N}1/(b+3+i)^2. The actual `r248Arity b` is succ(succ b); `r249P b` is its rational cast. `p3bfInvSq` therefore has exactly the stated denominator. `p3bf_inv_square_series_converges` and uniqueness already supply convergence to kappa + 1/(2(b+2)). The four new candidates name the partial series, prove pointwise identification, convergence and unique value. This is the defining series of Hurwitz zeta(2,b+3), not a newly derived analytic continuation. DLMF 25.11.1: https://dlmf.nist.gov/25.11.E1 .

Using the existing `p3bf_partial_formula` and `p3bf_kappa_tail`, put H_N=1/(2(b+N+2)). Then Z_b-S_{b,N}=kappa-kappa_N+H_N with 0<=kappa-kappa_N<=H_N, hence H_N<=Z_b-S_{b,N}<=2H_N. Independently, for m=b+N+3, 1/(j(j+1))<=1/j^2<=1/((j-1)j) telescopes, so 1/m<=Z_b-S_{b,N}<=1/(m-1). The latter lower bound is stronger for m>=3. These are mathematical consequences, not new kernel inequalities in this delivery. The finite rational test checks finite telescoping brackets. Do not require the exact infinite numerical value to certify a finite error.

E5 also includes the existing exact geometric tail `p3bl_zeta_exact_remainder`. Do not conflate this sectoral spectral sum with Hurwitz or Riemann zeta. Trace on the correct nonconstant completed spectral carrier and domain compatibility remain open. No prime selection follows from geometric factors for composite q.

## Top-down sources and limits

Kozyrev (2002), Wavelet theory as p-adic spectral analysis, DOI 10.1070/IM2002v066n02ABEH000381, arXiv:math-ph/0012019; Kozyrev & Khrennikov (2005), Pseudodifferential operators on ultrametric spaces and ultrametric wavelets, arXiv:math-ph/0412062; Kozyrev (2007), Wavelets and spectral analysis of ultrametric pseudodifferential operators, DOI 10.1070/SM2007v198n01ABEH003830. Primary author abstracts and publication metadata checked. General ultrametric wavelet eigenbases are a relevant independent comparison. No matching eigenvalue/domain theorem claimed; full paper/operator comparison still open. Reuse G683/G684 and G444/G449/G690/G698 before any new operator construction. Keep separate p-adic arithmetic, ultrametric boundary, and energy response.

## Scope and next actions

Formalize only the remaining meaningful sharpness witness, after confirming membership and exact front cut; compare trace carrier before spectral identification. No artificial thread, no unconditional classical completeness, no general selected-label or bilateral/wired claim. Rev48 and T19 remain open. The ten new candidates are outside the configured Lake inventory; the 48 patched 3.0089 candidates are configured for the next host integration. No `lake build` or new kernel check here. Exact model tests do not imply Lean elaboration.
