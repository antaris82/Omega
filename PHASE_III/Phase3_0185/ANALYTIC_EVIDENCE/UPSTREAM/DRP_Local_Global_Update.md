# Global evolution versus local register evolution on Ω Response

This revision replaces the previous `GenesisDRPProtectedBridge.lean`.
The actual global protected update (W=V^2G) and its carrier are unchanged.
The targeted Lean 4.35.0 check uses Phase 3.0177 with the existing DRP
overlays. Ten new endpoints extend the existing 79; no Mathlib or classical
choice is used. No full project build or finite primitive synthesis is
claimed. The 3.0184 project report was used as research context, not as the
native build baseline.

## Exact regional law for the resolved record coordinates

Let (r_{b,j}(x)) be the normalized signed coordinate of the symmetric
register packet at age (2+2j) in channel (b). Let (s_b(x)) be the
corresponding signed source-bank coordinate. Then
[
  r_{b,0}(Wx)=s_b(x), qquad
  r_{b,j+1}(Wx)=r_{b,j}(x).
]
The register is an exact driven shift for these resolved observables:
old records require no hidden correction, while each fresh record
requires a source boundary value. This does not assert a closed
regional law for the complete vectors in the two register cuts.
Equality of the next resolved register coordinates is equivalent to
agreement on both current resolved coordinates and the two boundary
values. Every pair of boundary amplitudes can be realized while both
full register cuts are zero. Hence the missing data are genuinely
independent, not a change of notation or a loss caused by squaring.

## Failure of regional autonomy on the full preparation class

No map on the resolved register coordinates can advance all global
starting states. Even keeping both complete fixed register projections
does not give a closed autonomous map on the full carrier.

Moreover there is no uniform finite register-only observation horizon
that restores exact prediction over arbitrary global preparations. For
each delay, an actual inlet packet of energy 2 has precisely the same
two full register vectors as the zero state through that delay, then
has register energy 2 one round later. This delayed witness concerns
the full cuts; at its first appearance it lies at the front rather
than in an age-resolved certified write cohort. The construction does
not exclude better predictions from a declared narrower preparation
class, a sensor that resolves the inlet, or known source data.

The global law is still reversible and deterministic. The failure of
regional autonomy supplies no stochastic event law. The constructive
gain for DRP is an exact input-driven local model whose missing data
can now be specified, instead of treating local stationarity or a
Markov evolution as automatic.
