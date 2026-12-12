# CNNA: an actual Ω orbit does not sample the uniform trigger fraction

## Question

The 3.0189 discussion reduces the proposed two-cell deterministic race to (p_L(w)=\mu(q<w)). A uniform fraction (q) is necessary and sufficient for exact energy-proportional frequencies in that race. Does a repeated primitive Response rotation itself provide such a fraction? Here the sampling operation is empirical counting of every step of one fixed autonomous orbit. The two measured components belong to a concrete invariant plane, not to the full proposed four-dimensional trigger geometry.

## Actual Ω test

Repeatedly apply the primitive binary–ternary **two-reflection step before any lateral transport**. Its invariant plane consists of a mouth mode (M) of energy one and the orthogonal transverse shadow (Z), dark at the fixed binary cut and of energy (7/64). The actual state (aM+tZ) evolves by
[
  (a,t)\longmapsto(-3a/4+7t/32,\;-2a-3t/4).
]
No projection, reset, across-step averaging, or prefabricated random seed is part of the evolution. The fixed cut reads energy (a^2), and the complement on this plane has energy ((7/64)t^2). The two-reflection order, orbit closure, raw readouts and isometry are kernel-checked in the native formulation; the rational specialization uses the existing binary–ternary coefficients and was checked independently by exact arithmetic.

Set (t=8b), so the coefficient matrix becomes ((a,b)\mapsto ((-3a+7b)/4,(-a-3b)/4)), and let
[
E=a^2+7b^2,quad D=a^2-7b^2,quad F=ab,quad
I=D^2-28F^2=2D^2-E^2,quad H=-3I+4DF .
]
Then (E) is constant and the pair ((D,F)) obeys ((D',F')=(D/8-(21/4)F,(3/16)D+F/8)). The resulting fourth-order transfer equation is exactly (H_{n+1}-H_n=6 I_n). Its general scalar polynomial form and finite prefix telescoping are kernel-checked; the coefficient specialization and finite examples are separately checked with Python Fraction. The moment interpretation below is analytic.

## The empirical-law obstruction

For every nonzero initial vector in this plane, the relative binary energy (q_n=a_n^2/E) satisfies
[
\frac1N\sum_{n=0}^{N-1}(q_n-1/2)^2=
\frac18+\frac{H_N-H_0}{48N E^2}.
]
Indeed ((q_n-1/2)^2=1/8+I_n/(8E^2)). The algebraic identity (D^2+28F^2=E^2) gives (|I|\le E^2), and (2|DF|\le D^2+F^2\le E^2). Even this weaker bound implies (|H|\le5E^2), but using (4|DF|\le E^2), which follows for example from ((|D|-2|F|)^2\ge0), gives (|H|\le4E^2). Thus the finite-prefix moment error relative to (1/8) is at most (1/(6N)), uniformly over all nonzero seeds on this plane.

A uniform fraction on ([0,1]) has the centered second moment (1/12), not (1/8). The discrepancy is therefore (1/24) in the limit, whether or not one invokes angular equidistribution. Since the total variation of (w\mapsto(w-1/2)^2) on ([0,1]) is (1/2), the supremum distance of the empirical cumulative distribution from the uniform one is at least (1/12-1/(3N)). Atoms and tie conventions cannot erase this lower bound on the supremum. The exact numerical check covered 6,400 step/prefix pairs from 80 nonzero integer-coordinate seeds.

This rules out one specific construction of the triggering measure: step sampling in the single invariant plane under the repeated primitive word, including mixtures of nonzero starting seeds if the step average is taken uniformly. It does not rule out a genuinely coupled multi-plane mechanism, a different geometrically motivated observable, or a separately derived preparation law. In particular no click or event selector was constructed. The next controlled comparison is between a word preserving the two trigger-plane energies and a word that actually exchanges those energies on the native four-mode carrier.

## Verification

Lean 4.35.0, detached target against the accessible 3.0177 archive and the existing mixed-arity/port overlays. No Mathlib, classical choice, sorry or native computational proof. Not integrated into the 3.0189 host result. An exact numerical script and the isolated target log accompany the source.
