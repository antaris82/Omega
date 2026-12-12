# Genesis bridges for the actual dark-history detector

The construction starts with the existing rootless Ω words, not a local
star or an external Hilbert matrix:

    finite words and child extensions
      -> Ω-relative anchors and nested/disjoint sector cuts
      -> sector reminimization on the named Ω Response carrier
      -> root shell and two child sectors on that same carrier
      -> primitive response list and its exact inverse
      -> bank darkness and finite history pairings

Arity 2 is a property of the specified original readout, not a restriction
on Ω. The chosen primitive word also uses arities 4 and 6. The proof of
projection identification by balanced word blocks is stated for arbitrary
admissible anchor arity, with the existing G551 rebase transport. The
enclosing-cut lemma is a condition on an actual finite word: if the input
is in the enclosing cut and each reflected cut lies within it, the full
word output remains there. It does not choose that cut, delete other
directions, or choose a physical dynamics.

## Verified bank bridge

The existing converter is a product of two reflections in actual response
lines. The front energies and their nested absorption give the two seed
overlaps 3/4 and 1/2 and the mutual overlap 5/12. The resulting signed
binary shadow coefficient is exactly zero. The scalar identities are
derived intrinsically in QStar by denominator cancellation and closed
TreeN equalities, rather than reducing a large raw quotient computation.

The true forward bank lies in the common kernel of the original cuts;
the false bank lies in the left cut. The common dark projection fixes
the former and annihilates the latter. Consequently it preserves
all-ages bank darkness of the backward precursors. Existing finite
Gram solution certificates now deliver the same energy-minimizing
candidate satisfying both full-cut and forward-bank darkness. This does
not imply that every jointly cut-dark state is bank-dark: a unit true
forward mark is a counterexample.

## Exact native reduction of the full-cut Gram

Each positive-delay precursor has a binary base shadow in the span of the
root Haar shell and four address modes. This is a carrier identity, not a
finite-depth approximation. The two original child cuts eliminate the root
shell and keep the four words 0, 1, 00 and 01 (forward address order). For
other binary modes, signed drift sends them outside both possible mouth
addresses before a sample; binary block totality identifies the rest as zero.
The list is a derived support bound for this word, not a finite carrier
substituted for global Ω Response.

For every pair of positive-delay slots i,j the full-cut Gram is therefore
exactly

    G[i,j] = delta[i,j] - sum over w in {0,1,00,01} of b[i,w] b[j,w],
    b[i,w] = B(A^(-i) mouth_i, HaarAt(w)).

The index i includes both a side and a positive delay. The displayed
shorthand denotes the matching side mouth and the corresponding power.
These four coordinates test the full cuts, not an arbitrarily chosen
four-mode substitute for them.

`FFResponseWordCertificate` is the proof-carrying replay type for primitive
reflection lists. For each cut it carries an actual projected state, its
cut-fixed proof, and its matching pairings against the balanced block tests
at the cut's own word addresses. The result is a kernel proof for the
actual response word on the named carrier, not a theorem about a new
model with similar coefficients. A stream of such certificates for the
rational current solver remains to be constructed; in particular this
addendum does not natively evaluate the sixteen escape-probe pairings.

## Native escape witness geometry

The four backward witnesses used for the uniform escape estimate are now
proved orthonormal on the actual named carrier, and each pairs to zero with
every positive-delay precursor, not just the first eight rounds. Their
nonzero overlap with the four visible coordinate directions must still be
connected to the exact rational trace.

## Boundaries of the evidence

Isolated targeted build on Lean 4.35.0 using the named Ω Response
carrier. No Mathlib, classical choice, or unfinished proofs on audited
endpoints. This is not a full integration build. The prior rational
two-round data and uniform escape estimate are not reclassified as
unconditional native theorems merely because the numerical arithmetic,
geometry, or a verification rule has been compiled.

Use `VERIFY_GENESIS_BRIDGES.sh` with the compiled CNNA carrier and
the five prior release ZIPs, in the order shown by its usage message.
