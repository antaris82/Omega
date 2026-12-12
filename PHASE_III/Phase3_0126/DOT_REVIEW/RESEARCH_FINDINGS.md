# Phase 3.0126: quaternionic lift, wandering carriers, and the topology of recovery

## Evidence tiers and baseline

The input is the staged 3.0126 full project, SHA-256
`baabcca84a6d0d2fb95dad748bfcb43cdaa7c5d2a58c38dcb8d070879917be6a`.
The original downstream E1/E2 package, core registry, and production graph
are not altered. The 3.0126 proof fixes keep the original mathematical
statements. The detached Lean scope and axiom profile are recorded separately.
The infinite-dimensional claims below are analytical and use the explicit
compatible classical real Hilbert realization in Phase 3.0117: dense
isometric realization of the named energy carrier with the actual response
projections extended as orthogonal projections. They do not prove that the
classical completion, topology, or choice of dynamics is intrinsic.

## 1. What exactly is lifted on the actual chain chart?

In the chain-increment frame of Phase3_0006.ChainHilbert the two whole-carrier
Response maps are A=R_2 and B=R_1 R_3. They are commuting involutions.
Phase3_0126.SpinWanderBridge verifies all eight Hamilton lifts of their
visible four-element action on the marked chart, not only the two generators:
the chart conjugation has diagonal signs (1,(-1)^b,(-1)^(a xor b),(-1)^a)
for visible bits (a,b). The sign bit drops out.

One actual embedded probe with coordinates (0,1,0,1) distinguishes the four
visible operations by its two marked coordinates. Thus the whole-carrier
visible action of these eight names has exactly the central two-element
fibres; it has not merely been shown that the centre acts trivially.
Left Hamilton multiplication distinguishes the two central elements on
the actual marked chart, verified using the chart unit and read/write maps.
Left multiplication is a separate, compressed action with chart-projector
unit, not a way to turn the same commuting Response endpoints into a faithful
action. The old six-letter visible commutator is exactly identity on the
actual carrier, while its lifted commutator is minus one. The restriction
obstruction is to an endpoint section respecting multiplication, not a
claim that every proposed spin bundle is impossible.

A new exact identification is R_1 restricted to the same chart: it *is*
Hamilton conjugation x -> conjugate(x). In particular it takes left
multiplication by q into right multiplication by conjugate(q), with the
order reversal checked on the actual embedded states. R_2 also takes one
letter but preserves orientation in this chart, so elementary word parity
does not determine chart orientation. The finite normalizer obstruction
explains why this matters. On a faithful sign block with I^2=J^2=-1 and
IJ=-JI, an orthogonal normalizer of the same Q8 family must preserve real
orientation. An automorphism of Q8 permutes the imaginary axes with signs,
preserving their multiplication and orientation, and is realized by unit
quaternion conjugation. After removing the corresponding left unit action,
the normalizer commutes with the complex structure I, hence its real
determinant is the positive squared modulus of a complex determinant.
R_1 works by exchanging the two families, not by normalizing the left one.

The positive Jordan pair, signed pair, and Hamilton commutator are not
interchangeable. The old E1 Jordan and E2 quadratic evaluation maps remain
the comparisons on the same marked chart. The present result adds the real
primitive's action on Hamilton order: symmetrizing a product kills its
alternating term; it cannot detect the difference i*k=-j versus k*i=j.
The already established compressed commutator retains that term. This is
not an identification of the global Response algebra with a Clifford,
Jordan, or Hamilton algebra. A responsible next external test is to
compare the new parity and both action orders with E2's oriented spatial
projection on the same chart, not to infer topological Spin from a sign.

## 2. A moving chart and a certified wandering window

The new transported frame applies the actual Ω Response isometry T_t to
each vector of an existing marked orthonormal frame. It keeps all the
pairings and intertwines the actual embedding and coordinate readout, and
conjugates the compressed left action to the one on the moved frame.
Read after transporting and write in the original chart is the identity.
That exact identity is on the named carrier, not just matrices.

Thus a chart obtained solely by transporting its predecessor cannot create
a nontrivial transition or holonomy in its own moving coordinates.
Independent markings, or a closed loop of other actual transition maps,
are needed. More generally, if T maps the first write-range into the
second, then read_2 T write_1 is a transition. Transitions compose for
compatible maps because write_2 read_2 acts as identity on that range;
it is not the global identity. This is the right domain condition for an
actual transition cocycle.

For a <= d, with W=P_d-P_a, the formalized exact budget is
`energy(x-Wx) = energy(P_a x) + energy((1-P_d)x)`.
The nested projectors, orthogonal adjacent spine increments, range
covariance under T_t, and the telescope
`W_(a,b) x + W_(b,c) x = W_(a,c) x` are on the same named carrier.
G707 supplies an auditable outer anchor at every rational tolerance:
every dominating d has outside residual energy at most eps(k).
The inner contribution remains exactly the observable energy at a,
not an unspecified remainder. This is a constructive conditional window
criterion: if a cuts the named approximation off, the only cost is
the outside tail. It does not show two-sided exhaustion for a fixed-arity
spine, nor identify the fixed-arity union with the all-arity carrier.
The omitted high-label directions are still an obstruction to doing so.

On the classical realized residual bank, a *selected* four-track numbering
gives a separate, genuine example with constructive finite-support density.
Use the actual disjoint binary/ternary residual modes and rebase into a
common gauge (R252/G717); let E_j be a chosen four-dimensional block of
normalized bank modes, indexed by j in Z. The truncation
`sum_{|j|<=N} P_Ej x` has squared error
`sum_{|j|>N} sum_{k=1..4} |x_jk|^2` on their closed span. This is an exact
tail modulus when a tail certificate for the state is supplied; there is
no uniform rate on its unit ball. The selected E_j are not asserted to
be the same as the geometric spine increments above.

## 3. Faithful spin and wandering can coexist, but only in the strong construction

On each E_j choose the same marked quaternionic basis. Let I,J operate
by left multiplication by i,k on each E_j, identity off the bank, and let
S shift all four tracks bilaterally, identity off the bank. These are
orthogonal and commute with S; [I,J] is -1 on the bank, +1 off it. A
nonzero locally invariant faithful real block must have dimension divisible
by four: a unit vector and its images by I,J,IJ form an orthonormal quartet
(skew-adjointness, anticommutation); the orthogonal complement is invariant
and one repeats in finite dimensions. One binary rank-one block cannot
carry the detected sign action. This lower bound concerns preservation of
each individual fibre, not arbitrary mixing of fibres.

Truncate I,J to |j|<=N, and replace S by the four corresponding odd cycles
of length 2N+1. These operators are special orthogonal of finite support
on the actual bank's connected carrier. The binary/ternary restricted
norm-synthesis result in 3.0117 supplies independently selectable primitive
approximants at arbitrary norm error eta_N -> 0. The approximants converge
in strong-* topology to I,J,S; multiplication, adjoints, and commutators
pass to that limit on bounded orthogonal families. This constructs a
faithful action together with wandering on one Response carrier, but
only after choices of bank, grouping, and approximating sequence. It is
not a single repeated primitive word or a derivation of physical time.

The same word budget rules out a finite implementation on an infinite
bank. If one word W of length L satisfies W^2=-1 on k invariant faithful
real quartets, then
`4k <= rank(W^2-1)=rank(W-W*) <= L(L-1)`.
For word lengths m,n the two-word commutator defection is at most 2mn:
commute the letters past one another and use R252/G564, with rank at most
two per exchanged pair. Therefore `[U,V]=-1` on k quartets implies
`4k <= 2mn`. Counts include all elementary reflections. These are
necessary, not optimal synthesis lengths; the single-word bound applies
to each of the two proposed generators separately.

Every finite-word commutator differs from identity by finite rank; every
norm-limit of those commutators differs by a compact operator. On a weakly
null orthonormal sequence in the bank this compact part tends to zero.
Thus the distance to the chosen limiting central sign is exactly 2
(operator and essential norm), even though strong-* convergence holds.
For the individual J, W-W* is compact for W in the word norm closure.
Complexify and take a weakly null sequence Jx=i x; then the imaginary
part of the diagonal coefficient of W tends to zero, giving
`norm_ess(J-W) >= sqrt(2)`. Nothing here excludes finite-word equality on
one specified nontrivial four-space at larger lengths.

There is also a topological obstruction distinct from the rank bound.
In disjoint actual-bank triples take the two perpendicular half-turns.
Both sequences tend strongly to the identity, but the commutator of any
two Spin lifts in each triple is -1. A Hausdorff topological double cover
with local section over this strong operator group, restricting to the
ordinary Spin cover on every such triple and identifying their signs,
would give lifts tending to the identity. Continuity would force their
commutators to tend to +1, a contradiction. This does not exclude other
topologies or a cover of a restricted subgroup with fewer such triples.
It explains why finite-chart spin data are not sufficient for gluing
through the strong closure used for wandering.

## 4. Regional persistence and an exact return transform

Take two disjoint ternary macro-cones at different first child labels,
and put a separate actual binary/ternary residual bank in each. Use the
local synthesis inside each macro-cone (3.0117 section 2), with both banks
rebased into the common gauge. Every selected primitive anchor is
contained in its macro-cone and disjoint from the other. The nesting and
disjointness laws therefore make every elementary prefix commute with
both macro projectors on the whole carrier. This is a true fixed-region
coarse record, not just a pair of orthogonal initial inputs.

With the chosen bank shift, fine cell location wanders: the initial bit
A or B is retained by the two actual fixed macro projections, while a
fixed single cell receives vanishing mass pointwise for all bank states.
For a bounded fixed projection P and shift S, pointwise escape on the
bank is equivalent to norm(P S^n f_b) -> 0 on each track seed. The proof
tests translates of the seeds, finite sums and contractivity. It is not
uniform on the bank unit ball: S is onto the bank so
`norm(P S^n|bank) = norm(P|bank)`. If W approximates the odd cyclic
restriction C with norm error eta, the correct moved cell at a time t
before wrap-around has mass >= 1-t^2 eta^2 on its seed. A fixed sufficiently
long primitive W also has a near-return at the cycle length. Every fixed
primitive word has pure-point recurrence in this realization. Thus no
indefinite exact wandering follows from finite-word control. Nor does
coarse-bit retention prove autonomous inter-bank interaction, metastable
formation, decay of all coherences, or selection of the preparation.

On that same cyclic seed define D_V(s)=sum_{n>=1} n^{-s}<f,V^n f>,
for Re(s)>1. An odd cycle of length L has D_C(s)=L^{-s} zeta(s);
the bilateral limit has D_S(s)=0 because the returns are orthogonal.
For a primitive approximant W of norm error eta, for any M>=1 and
sigma=Re(s)>1 the bound is
`|D_W-D_C| <= eta sum_{n<=M} n^{1-sigma} + 2 M^{1-sigma}/(sigma-1)`.
It follows from bounded telescoping for powers and the decreasing-tail
integral. The Abel resolvent of C on the same seed is (1-z^L)^(-1);
for S it is 1, with primitive error bounded by
`eta |z|/(1-|z|)^2` for |z|<1. The cyclic spectral measure is uniform
on L-th roots before the limit and Haar for the bilateral shift.

The zeta factor obtained here counts finite-cycle returns and disappears
in the limit on the proved half-plane. It is not the intrinsic spectral
zeta of an Ω energy operator, a bridge to the critical strip, nor an
identification with the arity zeta program. The next spectral obligation
is a common invariant domain joining this cyclic Response construction
to the intrinsic Green/Hamilton operator and its certified remainder.

## 5. What can resolve the central sign?

On a single pure state wholly in the selected negative-sign bank, the
central sign is a global minus sign and all quadratic readouts agree.
In contrast, with orthogonal unit reference a in the unaffected sector
and b in the bank, (a+b)/sqrt(2) and (a-b)/sqrt(2) are orthogonal. Their
two macro-cone weights still agree. A cross-cone projection onto their
sum direction distinguishes them exactly as an abstract full-carrier
readout. By the all-arity primitive tomography of 3.0117, the supremum
contrast of actual primitive conjugates of any nontrivial sector
projector is 1 for these two real states on this realization. This is
an approximation statement, not exact primitive projection synthesis.
The macro-confined primitive alphabet cannot recover that contrast:
all its conjugated macro readouts preserve the same sector weights.
Hence a record-preserving restriction can hide the sign without losing
it in the larger observable family. No autonomous interaction, detector
event, or intrinsic operation-selection rule follows.
