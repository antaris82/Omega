# Research findings — Phase 3.0084

## Evidence and scope

Host 3.0083 productively integrated the seven Phase3_0082 declarations and checked all twenty-six Phase3_0083 public declarations in isolation after the line-preserving host fixes. The 3.0083 Corpus Review Rev2 is the parent. Its review documents, independent scripts, and corrected bridge interfaces are retained. The host patch and registry substitution were applied exactly. All 1,899 externally confirmed module hashes and 111 host log manifest hashes agree. The graph append is the actual host export (N7/T120/V375). The 26 patched declarations are configured for integration, not yet reported as integrated. No new local Lean executable or kernel run is available.

The new candidates reuse LocalStar finite energy and Green infrastructure. There is no new mathematical number carrier, analytic completion, or solver independent of the existing finite network theory. The primitive tree and R21 architectural contract are unchanged. The earlier refactor remains unapplied.

## Finite potential bridge on the named carrier

Use q = succ b (q >= 1), a : LocalStar.Energy.FinPot q. The witness depth is a.dep. The existing G429 `omegaRadialCenters` supplies the duplicate-free canonical word ball, not a possibly duplicated support list. The data function on these centers is obtained by the existing relative-word scan and `ArityEmbedding.liftWord`. Its equality to a.fn on the selected word chart is proved as a candidate. Outside the selected chart the data function has no asserted potential semantics. The actual potential is the existing `omegaFiniteCoMovingPotential` of the selected point moves. Each side cone carries the selected ancestor value, so excluded edges have zero drops. This is not pointwise zero extension on the full primitive Omega tree.

G348 provides exact interpolation and exterior zero; G429 provides the carrier coverage for these same centers and markings. Coverage is transported through a move with the same vertex and marking, since the cover is independent of the amount. The candidate `p3ch_finite_potential_word` identifies all selected word values, including those outside the finite support. Incoming coordinate = -a([]); on a selected outgoing edge (w,c), coordinate = a(w)-a(c::w); outside the finite radial carrier the drop vanishes. The named vector is the existing `p3cbMovesVector` of these moves, so its coordinates are supplied by the already verified `p3cb_moves_vector_coordinate`. `p3chChartEdge` is the word-edge to primitive Omega edge chart; its injectivity and exact cut membership use G259/G264/G266 and `Tfull_edge_iff`. Neither an arbitrary section nor a classical witness is assumed.

The candidate energy identity is

    pair(X,X) = ofQ (energy0 a + a.fn [] * a.fn []).

Proof route: G593 fixes X under the finite edge projection on the full covering cut (including incoming edge), converts the pairing to a finite sum of squares; duplicate-free chart correspondence and `sumL_perm` transfer the outgoing edge sum to the existing `energyT (Tfull q (succ a.dep))`; `energy0_eq_energyT a.vanishFrom` supplies exactly the LocalStar global finite potential energy. The LocalStar `dE` orientation is child minus parent, the Omega drop is its negative; squares agree. The root term is retained. The subsequent lower estimate is a direct reuse of `FinCoercive.coercive_lower` plus nonnegative root square, not a new coercivity result. At q=1 it gives zero lower constant, not a positive uniform bound. The embedding uses a whole finite ball; no asymptotic running-time claim is made.

The candidate `p3ch_finite_normal_row` reuses `p3bx_marked_pair_formula`: the incoming contribution plus the outgoing child sum yields, for every selected word w,

    <X,N_w> = ofQ (a(w)-parentValue(w) + sum_c (a(w)-a(c::w))).

The exterior parent value at the root is zero. On the center ball of depth N, assuming a vanishes outside that ball, this row is mathematically the action of the finite LocalStar network with frontier shunt q and extra incoming-root shunt 1. At N=0 both shunts act at the same vertex. The full Lean identification with the actual `actS` operator still needs a proof using finite incidence (`actT_eq`, `Tfull_edge_iff`, `present_Tfull`); the row identity is not that identification. A zero support witness and repeated entries in a FinPot witness are harmless because the chart ball is duplicate-free, although the exact external test does not model arbitrary support-witness presentations.

## Finite Green superposition and the incoming-root correction

`RootGroundedGreen.lean` uses the actual finite `GreenCore.gcol`, not `solveK` or `Ginv` of the limiting DtN operator. With T=Tfull q N and g=natCast q, H is the existing `actS T (levelShunt N g)`. The candidate `p3chCoreSolve` forms the finite superposition of Green columns; `gcol_act`, `actS_sumL`, `actS_smul` and `sumL_pt_mem` give H u=j on T. The root column w is gcol at []; its positive root value follows from `harmS_spec` and `csing_pos`.

For q>0, 1+w(root)>0. Put k=u(root)/(1+w(root)) and a=u-k w. The root equation gives a(root)=k and H a=j-k e_root. The candidate `p3ch_root_ground_solve` proves the corrected finite action H a + e_root a(root)=j on T. This does not assume the existence of an inverse, nor use a new general elimination algorithm. The source does not yet identify this corrected action with the Omega Gram row or build a zero-extended FinPot Galerkin solution for arbitrary named real input. q=1 and N=0 are included in the finite formula, whereas infinite geometric extension with 1/(q-1) is restricted to q>=2.

## Remaining obligations and reuse

1. Identify `p3ch_finite_normal_row` with the corrected LocalStar `actS` action on the common finite chart and construct a FinPot with the solved coefficients. Reuse NormalGalerkin after mapping the rational solution into the named carrier. Rational input approximation requires actual represented witnesses, not a general Hilbert existence theorem.
2. Lift front data to balanced detail-FinPot via G398/G435/G447/G543; the mean/detail and explicit recurrence are in the confirmed Corpus Review Rev2. Combine with the host-checked radial annihilator and named sector cut modulus. The constructive density and kernel decomposition are not closed by this delivery.
3. Cross pairing via R242 with the corrected rebased offset -|A|/t and potential amplitude -f_A, then G420/G441/G450/G560. No arbitrary-label generalization is claimed.
4. Rev48, bilateral/global T19, N6 literal k=0, B4, Sigma1, SequenceLifting and Fan remain open. No new thread is opened. Existing semantic links to Tasks 03–06/B10–B14 are retained and extended, without candidate graph edges.

## Evidence level

25 public static candidates in two modules. The exact model check includes 17,676 rational assertions, q=1..4 and depths 0..2, including comparison against an independently solved finite grounded system and explicit evaluation of co-moving moves on an extended alphabet. It is not a Lean proof or an execution of the project Green implementation. The prior 2,552-assertion check was reproduced byte-identically. The current snapshot is not a new full kernel-checked release.
