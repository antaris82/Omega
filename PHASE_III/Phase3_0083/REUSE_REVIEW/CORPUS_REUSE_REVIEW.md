# Corpus reuse review — Phase 3.0083

Status: documentation-only correction, 2026-12-02. The original host input remains the
unchanged `CNNA_Phase_3.0083_FullProject.zip`, SHA-256
`2d149d972355507f23a962260203d4bee483537933d0e812689e1eb1448cc8cb`.
This review is not the host result for 3.0083. The 26 candidates remain pending.
No source, Lake configuration, validator, frozen registry, or kernel graph is changed.

## 1. Correction of the research attribution

The regular-model pivot recurrence and uniform rational coercivity estimate in
the original 3.0083 findings rediscover results already present in the LocalStar
network theory. The mathematical missing work is their certified transport to
the named Omega energy carrier, not a new solver or a second analysis library.
The original model derivations are retained as corroborating computations.

The independent corpus review and its exact script are preserved in this
directory. The relevant existing signatures have been inspected in the actual
3.0083 sources. The referenced pre-existing modules checked against the
3.0082 external baseline match their recorded source hashes. This is a source
and provenance check, not a new kernel run.

| Existing source | Existing result | Remaining obligation |
|---|---|---|
| `LocalStar.FinCoercive` | `coercive_lower`, `cLow_eq`, `cLow_pos`, `coercive_bounds`: the same rational lower constant and weighted edge argument | Relate the Omega normal energy to `energy0` and the incoming-edge cost |
| `LocalStar.FinCoerciveB1` | `no_uniform_coercivity_b1`, `energy0_pos_def_b1` | Preserve the unary distinction; do not extend the positive uniform bound to it |
| `LocalStar.TreeSchur` | `schur_pivots_pos`, `schur_eq_dtn`, `schur_order_independent` with the actual nonempty-boundary and valid-schedule premises | Identify the finite grounded normal Gram operator, including the root shunt |
| `LocalStar.TailShunt` | `tailMap`, `ground_to_shunt`, `shunt_step`, `Kcore_schur`, `Kcore_pivots_pos` | Match indices, boundary and shunts |
| `LocalStar.WiredClosedForm`, `LocalStar.WiredLimit` | `wiredG_sub`, `wiredG_tail_bounds`, `wiredG_tail`, `wiredG_isModulus` | Transport to the regular finite normal system |
| `LocalStar.GreenCore`, `LocalStar.Shunt` | finite `gcol_act`; limit `solveK_spec`; `actS`, `extS`, `harmS_spec` | Use the correct finite operator, not the limiting DtN matrix |
| `Phase3_0071.NormalGalerkin` | `p3buNormalEquation`, residual orthogonality and uniqueness conditional on a solution | Construct rational solutions on the mapped finite chart |
| G447, G477, G478, G483, G543 | represented harmonic lift and energy, finite rational names | Construct the frontier analysis map and verify its actual coordinates |
| G420, G441, G450, G560 | root-mode coordinate and energy tools, cylinder pair, polarization | Identify the projected normal with a signed, centered root mode |
| G398, G405, G424, G443, G444 | finite Haar analysis/synthesis and linearity | Reuse for the frontier data rather than a new Haar analysis |
| `Phase3_0069.NamedEdgeModulus`, `Phase3_0053.FiniteDensity`, G544, G550, 3.0082 | existing modulus machinery | `p3cgDepthBound` supplies a data-valued bound; its proof already reuses `p3cf_cut_canonical_bound` |

The R21 architecture remains mandatory. This is an interface between independent
constructions; equality is to be proved, not declared. No new research thread
is warranted. The semantic links in `REUSE_LINKS.json` are not kernel T/V edges.

## 2. First bridge: finite potential, normal sum, and boundary

Let q >= 1, use words over `Child q`, and let a be a rational potential with
finite support, represented by `FinPot q`. Map its support to selected Omega
vertices using the existing word embedding. Use the existing co-moving moves
and `p3cbMovesVector`, with full selected marking, amplitude a(v) and distinct
support indices (or first aggregate duplicates).

For the ordinary gradient defined by child minus parent, the normal sum is its
negative. With the actual Omega orientation the same sum is the **positive**
edge drop:

`omegaEdgeDrop(U)(v,c) = U(v) - U(child(v,c))`.

At the incoming root edge the coordinate is `-a([])`; at a selected outgoing
edge it is `a(v)-a(c::v)`. All other coordinates vanish. Do NOT zero-extend a
vertex potential pointwise to all of the infinitely many primitive children:
this would generally introduce infinitely many nonzero drops. Instead, use
co-moving extension, constant on each excluded side cone, with the upstream
parent potential zero. On the named carrier, `p3cb_moves_vector_coordinate`,
the existing single-normal coordinate lemmas, and `r164EdgeCoord_ext` are
the appropriate starting points.

Hence the target energy identity is

    E(sum a(v) N_v) = ofQ (energy0 a + a([])^2).

It gives the known lower bound immediately from `coercive_lower`, and implies
the corresponding polarized bilinear identity by polarization or direct finite
edge summation. The Gram entry at each vertex is q+1, the entry for adjacent
centers is -1, all others are zero. The first two cases already exist in
`p3bw_marked_normal_energy` and `p3bo_adjacent_normal_pair`; only the missing
chart and nonadjacent-coordinate accounting should be added.

This identity on the actual named carrier remains an open Lean obligation.
It is not a new general coercivity theorem. The unary case has zero lower
constant and no positive uniform lower bound even with an incoming root cost
(e.g. a long constant path with two endpoint costs and growing vertex sum).

## 3. Solver bridge: an essential incoming-root correction

`GreenCore.solveK` and `Ginv` solve `Klim`, using `Wired.Ginf b` in `gcol`.
They must not be substituted for an inverse of the finite Dirichlet Gram
matrix. Read the actual signature of `gcol_act`: it applies on `Tfull b N`
with the finite `levelShunt N g`, positive g.

For the center ball of depth h >= 0, the finite normal Gram matrix is exactly

    G = H + e_root e_root^T,
    H = L(Tfull q h) + q D_front.

Here D_front is the diagonal indicator of the last center layer, corresponding
to q grounded outward children. The incoming edge contributes the extra unit
shunt at the root. When h=0, both shunts lie at the root, so G=[q+1].
For an empty center list use the empty solution separately.

Use the actual finite `gcol h (natCast q) y x` to construct

    u(x) = sum_y gcol(h,q,y,x) j(y),
    w(x) = gcol(h,q,root,x).

By `gcol_act` and the finite linearity of `actS`, H u=j and H w=e_root.
At the root w(root)=1/csing(h,q,root)>0, from `csing_pos` and the singleton
harmonic boundary datum. Thus the rational correction

    a(x) = u(x) - [u(root)/(1+w(root))] w(x)

satisfies G a=j, with a justified nonzero denominator. Indeed, H a is j minus
the same scalar times e_root and a(root)=u(root)/(1+w(root)).
This is an algebraic reuse of the existing finite Green solver, not a new
matrix-inversion implementation. It also works for q=1; the use of the
infinite limiting conductance would fail there.

The leaf-to-root pivots are d_0=q+1, d_(m+1)=q+1-q/d_m. With d_m=1+g_m
the recurrence is `TailShunt.tailMap`. For q>=2 the exact source formula
from `wiredG_sub` gives

    d_m = 1 + wiredG(q,m) = q + (q-1)/(q^(m+1)-1).

The q^(-m) upper tail bound is `wiredG_tail_bounds`; `wiredG_tail` transfers
it to the existing epsilon rate. At q=1 the fraction above is not applicable;
directly d_m=(m+2)/(m+1)>1.

The matrix identity, finite Green superposition and root correction are
mathematically derived, model-checked and not yet kernel-proved for the
actual Omega chart. Before a production proof, search the existing generic
finite sums and Green identities for each step.

## 4. Frontier analysis for the represented flow extension

For N>=1 let W_N be the rational finite residual on edges through depth N,
including the incoming root edge, satisfying the normal balances for all
centers of depth < N. Extend each frontier incoming flow w_v equally among
q children, recursively. Its extra energy is exactly
`sum_v w_v^2/(q-1)` for q>=2.

To reuse the *existing* balanced Haar lift, first remove the known radial
component. Let alpha = W_N(e0)/R_A(e0) and subtract the restriction of
alpha R_A from the finite data. The corrected data W'_N have zero incoming
flow and retain the interior and root balances. The radial vector has exactly
the equal-split tail profile, so subtracting before extension commutes with
equal-split extension. For N=0 the single incoming datum is represented by
the radial component alone.

In the parent-minus-child orientation, integrate the corrected flow on the
finite chart with U(root)=0. At a frontier vertex v of depth N let w'_v be
its corrected incoming flow. The cylinder boundary value to be encoded is

    h(v) = U(v) - w'_v/(q-1).

At a descendant of additional depth m the extension is

    U_m(v) = h(v) + w'_v q^(-m)/(q-1).

Thus there is an explicit rational finite boundary-data function: use the
existing level Haar analysis (`omegaLevelHaarAnalyze`, with reconstruction
`omegaLevelHaarSynth_analyze` in G398) and balanced FinPot/lift construction.
G405 is a candidate module for the zero-extension transport, not itself
the declaration site of `omegaLevelHaarAnalyze`. Prove the represented lift
has the prescribed finite and tail coordinates using the existing Kirchhoff,
trace and uniqueness results. Add alpha R_A only after that comparison.
No global completeness or selection of witnesses is assumed.

This is the missing analysis map proposed by the independent review.
The formula and tail-energy identities have been checked in a separate
rational model. The actual represented flow extension is still open.

## 5. Cross-pairing: fix the amplitude sign before transport

For the common regular B-sector, t=|B|>=2, define
`f_A(i)=1_A(i)-|A|/t` for i in B. For general label sets A, D only their
intersections with B matter; the following uses A,D subsets of B and a
canonical B compatible with the existing anchor.

The actual source convention is crucial:

* G0a: `omegaOutFlux` = parent minus child.
* G0b: `omegaEdgeDrop` = `omegaOutFlux`.
* G255: `omegaNoteSectorProfile` = amplitude times (1-q^(-depth)).
* G264: `omegaSectorLevelDrop` = profile at n minus profile at n+1.
* G596: marked normal has +1 on selected outgoing edges, -1 on incoming.

Consequently, `omegaShiftedHaarMode` with positive amplitude a has
first outgoing drop `-(1-1/t)a`. To represent `P_B N_A` with first outgoing
drop `(1-1/t)f_A`, use the **potential amplitude -f_A**, not +f_A.
The sign cancels in the pair of two modes, but not in an identification of
the actual vectors or a mixed pairing.

A short alternative to a new orthogonality calculation is the existing
trace-offset comparison `r242_reminimize_of_offset_eventual`.
Represent N_A as the one-move vector using G338 and 3.0078. On any nonempty
selected word in B with first child i, its rebased potential is `-1_A(i)`.
The root mode from G560 with amplitude `-f_A` and zero root value is
`-f_A(i)(1-t^(-depth))`. Their difference is the constant `-|A|/t`
plus the decaying term `-f_A(i)t^(-depth)`. The existing geometric epsilon
bounds can justify the squared-error premise. Include the balanced mode
with `omegaHaarCompletion_includeUnion` and use
`omegaHaarCompletion_reminimize_fixesStage` (G552) to identify its projection.
Then G420's mode energy, polarization and the block pair formula yield

    <P_B N_A,P_B N_D>
      = (1-1/t)(|A intersection D|-|A||D|/t).

This route is an open Lean proof, not an already established arbitrary-label
theorem. The potential-amplitude convention is established by the actual
source definitions. General noncanonical anchors still require a separately
proved relabeling or suitable generalization.

## 6. Next integration sequence

1. Keep the pending 3.0083 host input intact and receive the actual integration
   export and 26-candidate status. Do not mark the candidates kernel-checked.
2. Establish the word-chart/normal energy bridge and nonadjacent Gram case.
   Reuse FinPot, the co-moving coordinate lemmas and FinCoercive.
3. Discharge the finite normal equations with the finite Green/root-shunt
   correction; invoke NormalGalerkin and the generic best-approximation lemmas.
4. Realize the frontier extension through existing Haar machinery, with explicit
   coordinate identities and tail-energy control. Combine with the named cut
   modulus and rational coefficients to prove constructive density.
5. The root-mode cross-pairing is a separate, shorter bridge and can proceed
   independently after the 3.0083 host result. Preserve the sign and trace
   normalization. Do not infer higher-order selection reconstruction from pair
   data alone.

The existing Hilbert/sector thread is extended by these bridges and connected
semantically to Tasks 03–06 and B10–B14. Rev48, T19, the complete constructive
sector decomposition and general relabeling remain open. No old kernel
dependency is changed and no new kernel edge is claimed.

## 7. Exact checks and status

`bridge83.py` (original independent review) was replayed successfully:
12,638 exact assertions, exit code 0. `REUSE_BRIDGE_EXACT_CHECK.py`
adds 7,395 exact assertions: 235 finite root-shunt, 6,200 mode-pair/orientation,
960 frontier trace and energy checks. The finite root-shunt checks compare
the algebraic correction with a separate direct rational matrix solution.
They include q=1 and the one-center case. These are finite-model checks,
not validation of Lean source or infinite-carrier representability.

The original 3.0083 source set and pending host status are unchanged.

## Independent confirmation and interface refinement

See [Confirmed bridge interfaces](CONFIRMED_BRIDGE_INTERFACES.md) for the independent review, corrected rebased offset, and exact finite Haar reconstruction route. The host confirmed both previous CLEAN_VERIFY runs; the 26 Lean candidates remain pending.
