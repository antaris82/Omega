# What selects the directed Response transport?

Independent review of `CNNA_Phase_3.0133_DirectedCaptureSpectrum_FullProject.zip`,
SHA-256 `8a96517d7d31e77e056f32f327875ab922fe0a152f2d9ecc093f4a6a6f7d6e4a`.

All 60 staged 3.0133 profiles pass with the exact archived sources, including
the intrinsic TreeN ports and directed capture. The kernel run reuses compatible
registered core objects; it is not a full release build or a Mathlib verdict.
New detached modules do not modify any archive source. The analytic
operator-algebra results assume the same compatible Hilbert realization as
3.0117–3.0133, and its norm synthesis / compact ideal result. The Genesis
order and parent-to-child orientation are retained throughout. No dynamics
of physical time, preferred arity, particle, or measurement is assumed.

## 1. The entire spine readout still does not select the operator

Let U be the existing one-step forward transport, and Q any actual binary
sector rooted in a side branch. For every spine cut P_(z,b), either Q is
nested inside P_(z,b) or Q is edge-disjoint from it. This is precisely
the binary-side geometry checked by BranchAccess and ThresholdReach.
Therefore R_Q=2Q−I commutes with **every** spine P_(z,b), not just one
arity. The alternative F=U R_Q preserves the energy pairing and has the
same spine covariance as U. In particular for every n, z, b, x, y,

    B(P_(z,b) F^n x,P_(z,b) F^n y)
      = B(P_(z,b) U^n x,P_(z,b) U^n y).

SpineTwist.lean checks this with the project's intrinsic iterator, and
checks distinct same-sign and opposite-sign unit witnesses, ruling out
equality up to a global scalar. The difference is not a phase convention:
a coherent combination of the two states has a different cross term
after the update. The full Response operator algebra can see such cross
terms under the existing finite-rank comparison. F also normalizes the
norm Response algebra, since U normalizes it and R_Q belongs to it.

Even requiring shift homogeneity does not suffice in the completed
comparison. Translate the same side cut Q to all integer positions on
the spine, giving pairwise orthogonal Q_j. Let R=2(sum Q_j)−I with
strong sum. R commutes with U and every spine readout. For an off-spine
generator at base j, all Q_i with i≠j are disjoint from it; conjugation by
R acts there like conjugation by R_(Q_j). Spine generators are fixed.
Thus R normalizes the same norm Response algebra. UR is a non-scalar
alternative that **also commutes with U** and has the same spine
readouts and captures. This infinite-twist statement is analytic, not
a claim of finite primitive generation.

In contrast, once the covariance on **every marked sector projector** is
specified, `p3sel_covariant_unique_scalar` already identifies the lift
up to a global unit scalar. Thus directed geometry selects the forward
translation from a stipulated signed translation comparison, but even
all-time/all-arity spine observations, normalization of the algebra, and
spine homogeneity do not specify the full covariance. The alternative
does not assert that F implements the same action on the marked side
generators. The selection problem has become this explicit distinction.

## 2. Classification of the entire essential spectrum, not just fixed points

Write A for the complex norm Response algebra, K for the compact ideal,
and p_(v,b) for the image of the actual sector P_(v,b) in A/K.
R252 gives commutation modulo K. Thus A/K=C(X), and the clopens defined by
these projections generate the topology of X. Arities in this section
are physical arities >=2, not their TreeN offsets.

**Sector refinement.** For any fixed finite arity b, the sector-projector
difference between a root and the sum of its b same-arity child projectors
is finite rank. Its range is exactly the root Haar block of dimension b−1.
RootShell.lean checks on the actual named carrier: the root block is killed
by each child projector, every block strictly below the root is fixed by
its unique immediate-child projector, and the root block is total on the
sector subspace orthogonal to all children. The last proof uses R249 block
density, not a primitive graph Laplacian. In the compatible Hilbert
realization the finite balanced amplitude space has dimension b−1 by
the R249 block pairing, and the analytic rank statement follows. Hence
p_(v,b)=sum_(c<b) p_(vc,b), a disjoint clopen partition.

**Classification.** Apart from the already witnessed all-negative
character, the points of X are precisely pairs (xi,m), where xi is a
forward ray up to eventual agreement and m>=2 is a finite arity such
that a tail of xi uses only labels <m. For an anchor (v,b), the value is

    chi_(xi,m)(p_(v,b)) = 1
        iff  b >= m and the b-sector rooted at v contains a tail of xi.

The tail condition is about the actual labeled sector, including the
finite path from v to that tail; it is not just eventual boundedness
of edge labels and not an identification by a primitive metric.

Proof of necessity: start in any positive sector. At each same-arity
partition exactly one child stays positive, giving a positive ray.
Two positive sectors cannot give distinct rays, since sufficiently
late incomparable roots yield disjoint sectors. Let m be the least
arity of any positive anchor; repeating the refinement there gives the
same ray. Any sector of arity b>=m containing a tail contains a
sufficiently deep positive m-sector by the actual nested-anchor order.
Conversely all positive sectors contain the ray and have arity >=m.

Proof of existence: for a finite set of tested anchors and a pair
(xi,m), go far enough along xi beyond their depths and past all path
failures. Take the child there with label m−1 and a binary bank inside
that child's cone. In a tested b-sector with b>=m and with the required
tail, the bank is fixed by actual nesting. For b<m the new edge is
omitted; for a sector missing the tail, the deeper child lies outside
its admissible reach. In both cases the bank is killed by actual
disjointness (the tested anchor cannot be a descendant of the deeper
child). Thus the finite joint sign projection is identity on an
infinite-dimensional subspace, and is nonzero modulo K. Compactness
of the character space yields the simultaneous point. This construction
does not require the chosen perturbing child edge to differ from xi's
next edge. Uniqueness follows from the evaluations. The all-negative
point uses the high-label/finite-alphabet witnesses of 3.0130 and 3.0133.

The formula gives the topology via its clopens; it is not asserted to
be a product of an old end topology and a discrete arity space. In
particular a single end can carry several different threshold points.

## 3. The extended algebra modulo compacts has a faithful crossed-product model

Use B=C*(A,U) with the actual forward translation U. Translation acts
on X by moving the represented ray and retaining m. The periodic
points are exactly the fixed points F0: the spine-ray thresholds and
the all-negative point. Any other ray has a unique side base j, and
translation moves j by one. Every fixed threshold is approached on
arbitrary finite lists of clopens by rays leaving the spine far forward
at label m−1, then continuing with zeros. For the all-negative point take
a side label beyond all finitely tested arities and a side base beyond
their tested side bases. Therefore the nonperiodic points are dense and
translation is topologically free, although it is not free everywhere.

The canonical surjection from C(X) crossed with Z to B/K is faithful:
it is faithful on C(X) by construction and the topologically free
action has the ideal intersection property (Z is amenable, so the
full and reduced crossed products agree). Equivalently, on a finite
Fourier polynomial, localize to a small neighborhood of a free point
where the scalar coefficient is large and whose finitely many tested
nonzero translates are disjoint. This kills the other coefficients and
proves the required quotient norm lower bound for the faithful
conditional expectation. See Archbold and Spielberg,
[Topologically free actions and ideals in discrete C*-dynamical systems](https://www.cambridge.org/core/journals/proceedings-of-the-edinburgh-mathematical-society/article/topologically-free-actions-and-ideals-in-discrete-cdynamical-systems/EE64FF2620AF46DA4774C15C1D5EB0BA).

There is a concrete additional decomposition. For Y=X minus F0, let
Y0 be the rays departing at side base zero, with their thresholds.
Each base slice is open: it is the union of the positive clopens of
side anchors at that base. Every side ray has such a positive anchor.
Thus Y=Z times Y0 equivariantly. With the counting action on Z, the
covariant generators give the usual matrix units, yielding

    B/K  is isomorphic to  C(X) crossed with Z,
    0 -> C_0(Y0) tensor K(l2(Z)) -> B/K
      -> C(F0) tensor C(S^1) -> 0.

The right hand term is the fixed-character circle family already
found in 3.0133. It does not account for the moving-ray ideal. In
particular the ideal is not a direct sum over only the fixed arity
thresholds and there is no assertion that the extension splits.
The crossed-product and full spectrum claims are analytic, not certified
by the Lean kernel.

## 4. A changed projector family need not mean a changed algebra

Within the compatible energy realization, a parent-preserving relabel
acts on pinned potentials by pullback and regauging. It preserves energy;
finite terminal minimization problems are transported by bijection of
edges, terminal data and admissible extensions. This is the operator
used to carry sector projections to the relabeled regions. It does not
declare a child permutation to be a symmetry of the marked Genesis.

**One local relabel preserves A.** A permutation only at one node,
transporting the descendant subtrees by their relative words unchanged,
affects a given selected sector only if it includes that node. Split the
sector along the finite path to that node, and then into its same-arity
child sectors. All remainders are finite root blocks, by Section 2.
The unchanged side sectors and the permuted whole child sectors are
actual projections; the relabeled finite blocks are compact. Thus
each conjugated generator is in A, and the inverse permutation yields
equality. This extends to a finite composition of local relabels.
It does not assert preservation of the specified generator list.

**A recursive relabel can fail.** In one fixed off-spine subtree swap
labels 1 and 2 at every descendant, fixing label 0. Denote the conjugated
binary root projection by Ptilde, selecting {0,2} rather than {0,1}.
For any fixed finite list of ordinary Response anchors, walk far enough
down the zero ray and leave it at label 2, at a new base v_N in that
subtree. Two unit packets can both be fixed by the actual ternary cut
rooted at v_N: the relabel of an admitted binary mode for one, and a
binary mode in the label-1 daughter of v_N for the other. The first is
in ran Ptilde and the second in ker Ptilde (its preimage leaves the original
binary cone). Every tested anchor either contains the entire ternary
test cone or is disjoint from it: earlier ancestors able to reach it
admit label 2 and hence have arity at least 3, while the other tested
roots cannot reach it after choosing N beyond the finite list.
Consequently the finite primitive algebra has identical expectations on
both packets. Their Ptilde expectations differ by 1. Taking finite
algebra approximations proves dist(Ptilde,A)>=1/2; the scalar (1/2)I
attains it. Thus the loss of algebra covariance is real for this
infinite relabel. This argument neither forces the finite local case
to fail nor prescribes an ontology for the labels.

## Evidence separation

The staged and detached profiles concern the actual carrier. The finite
checker tests the displayed sign/address condition and same-readout
counterexample exactly, but is not a substitute for the Hilbert and
crossed-product proofs. No generalized symmetry is added to the
production Lean project and no full release verdict is claimed.
