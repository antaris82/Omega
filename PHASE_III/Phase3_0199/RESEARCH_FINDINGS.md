# 3.0199 - Continuum interface and exact logical readout

Status: HOST_0199 integrated 0197/0198/0198a (97 targets) and checked 21 isolated 0199 goals after the dsimp-only patch. The analytic angle specification and continuous group limit are not kernel theorems. See original reviews and logs in HOST_EVIDENCE.

## Common oriented carrier
On the actual adjacent response plane, g=lambda(1-lambda)>0. Normalize K by sqrt(g) using the existing constructive square-root operation. The ordered unit frame (e,Je), J=K/sqrt(g), gives C(x,y)=xe+yJe and R=(B(e,-),B(Je,-)). R C=id, C preserves pairing and intertwines the standard quarter-turn. T_ij=C_j R_i is an isometry on the chart image, has inverse there, satisfies the cocycle and intertwines J. This does not yet identify an independently specified bridge pi. Choice of ordered anchors remains explicit.

Orientation correction: K=PQ-QP and U=(2P-I)(2Q-I) imply U-U^{-1}=4K and (p/4)(U^2-I)=U(pK). Since U tends to -I and pK tends to J, this gives -J, not +J, on the identified J-oriented carrier. Equivalently U^2 has angle -4 arcsin(sqrt(lambda)) in (e,Je), with p arcsin(sqrt(lambda)) tending to 1. For t>=0, U^(2 floor(pt/4)) tends to exp(-tJ). Reverse the word for exp(tJ). The earlier positive angle was in the opposite frame (e,(Qe-lambda e)/sqrt(g)). Time scaling is chosen, not derived. This analytic limit is not a new kernel theorem.

## Exact rational comparisons
For n>=1 use the native R235 trace A, odd, denominator D=2^(n+1), B=D/2 even, a_n=A/D. R_0=1,R_1=A,R_(j+1)=A R_j-B^2 R_(j-1). Induction gives every R_j odd and nonzero. Put phi=acos(a_n) in (0,pi). Chebyshev recurrence gives R_j=B^j sin((j+1)phi)/sin(phi). Consecutive arguments differ by phi<pi; no endpoint is a multiple of pi, since R_j is nonzero. Thus the number of sign changes in R_0,...,R_(d-1) equals floor(d phi/pi). For 0<=k<=d,d>=1, phi/pi<k/d iff this count is <k. For n=0 handle q=0 directly. This bounded procedure avoids the Markov-principle inference from no tie to termination. The host-checked native arithmetic core establishes parity/nonzero and recurrence/count consistency; the analytic interpretation and full specification are not yet formalized. Unary arithmetic is not a performance claim. The exact Python check is independent evidence, not a proof.

## Minimal autonomous observation refinement
For any read r and step U define H(x)(n)=r(U^n x). Equality of H is invariant under U by shift. The quotient by equality of H supports read and step. If an encoding E has a deterministic step and read commuting with U and r, equality of E implies equality of H; hence the H quotient is the coarsest autonomous observational refinement (on the reachable image, no global section assumed).
For the nonresonant circle rotation, with 0<w<1, the comparison arc I of normalized length w has no nontrivial translation symmetry. For distinct phases at circular distance delta>0, the symmetric difference of I with its translated arc contains an open interval of length min(delta,w,1-w). The dense positive rotation orbit meets it. Therefore infinite binary future histories distinguish phases. If the maximal circular gap of the first N translated sample points is g_N<min(w,1-w), identical first N labels imply delta<=g_N. These are analytic consequences conditional on the established irrational rotation/density, not kernel-checked circle theorems. At w=0 or 1 the conclusion fails (constant read, up to endpoint conventions). Finite histories have at most 2k positive-measure words for k cuts; endpoint-only words under arbitrary tie conventions are not included. No independence or event ontology follows.

## Next obligations
Bridge compatibility on one response-derived carrier; production integration of the host-isolated 0199 modules; full constructive comparison specification; quantitative phase discrepancy; intrinsic clock; independently justified event object/back-action only after the continuum side is established.

## Host review refinements

Orientation: the cos-squared convention in G570 fixes the negative generator for the stated word. U^2 commutes with J; changing the ordered unit anchor rotates coordinates by SO(2), which commutes with the plane dynamics. This is an analytic gauge statement beyond the verified transport identities.

For the comparison, use the native b-coordinate ratio of powers (r235Powers / ffArcPow) as the next route to the finite winding count; no trigonometric function need be evaluated. The future quotient is a setoid construction, not a decidable equality algorithm; numerical 1/epsilon separation behaviour is not a proved uniform rate. G249's distance on fixed siblings equals two at any arity, hence cannot alone recover the p-dependent reflection scaling. An actual word-to-path cost relation is still needed.

Future work: the linked CLASSICAL_REALIZATION_THREAD.md specifies algebraic and logical realization of existing Zorn, quaternion/octonion/split, Lie, Clifford, Spin, holonomy and spectral zeta structures. This is deliberately separate from the current formal release gate.
