# Two-round Gram and an all-finite-horizon lower bound

## Scope and evidence

This is an exact rational calculation for the fixed 180-reflection, two-transport
transition A in the detached autonomous detector review. It uses the actual
binary, quaternary and senary cuts and root addresses; digits in this note are
root-first, the reverse of Lean's stored address lists. The metric is the
energy pairing on Ω Response, not primitive-tree distance. No depth
truncation, floating-point rank test, initialization reset or event law is
used. The identification with the Response carrier and the all-horizon
argument below are analytic. The upstream detached integer certificate is not included in this native
project. The arithmetic comparison below is Python-only here; the actual
Response pairing bridge remains open. See the 3.0158 host review for the
separately confirmed native results.

## Exact coefficients

Order slots L1, R1, L2, R2. The joint full-cut dark Gram is

    [ 5/9              0                44449/295245                 0 ]
    [ 0                5/9             -98993/590490                 0 ]
    [ 44449/295245    -98993/590490      120517392283/154968195600     0 ]
    [ 0                0                0                            1 ]

Its third LDL pivot is 19695447689/28697814000 and its determinant is
19695447689/92980917360. The least eigenvalue exceeds 3/8 by diagonal
dominance. The second exact right precursor is entirely dark at the two
original cuts. The left has original left/right cut energies
6162797317/38742048900 and 9799614049/154968195600, respectively.
For a unit L2 amplitude with all other listed samples zero, the minimum
energy is 28697814000/19695447689. For unit R2 it is exactly 1.

## Why the current evaluator has no tail truncation

For arity q, use the actual characterization of the sector as square-summable
selected-edge currents with zero incoming root current and Kirchhoff balance
(`p3cf_reminimize_fixed_iff_flow`, Phase 3.0082). The native pairing is the
edge-energy pairing by polarization. In the compatible Hilbert realization,
orthonormalized sibling-contrast waves span that sector: pairing a current
within the sector with a contrast at a node computes q/(q-1) times its
outgoing contrast. This follows by Kirchhoff, since the total current
descending from each child is constant at every finite level. A current
orthogonal to all such contrasts has equal outgoing values everywhere and is
zero by the zero root incoming current. In particular a unit binary Haar
wave has child currents +1/2 and -1/2, each decaying by 1/2 thereafter.

For any input current X, define h_i at a node as its pairing with the
uniform tail rooted at child i (including the current on the child edge),
using factor q^(-d) at tail depth d. The wave's outgoing contrast for the
q-projection is (q-1)/q times the centered vector of h_i. If Y(w) is the
projected current arriving at the node, its projected children are

    Y(wi) = Y(w)/q + (q-1)/q · (h_i - mean(h)).

This agrees with all the contrast pairings and is therefore the orthogonal
projection. The implemented widths are 2, 4 and 6, exactly those of this
word. Higher arities are not removed from Ω. For these specific seeds and
this operator word, no edge of label 6 or higher is created: the translated
seeds have no such support and each projection is supported on its own cut.

Use a finite address trie containing all cut anchors and all Haar seeds.
Beyond every trie terminal the field is a finite linear combination of
uniform tails R_b(s) = b^(-|s|) for admissible suffix s. A selected q-cut
with prescribed entering current y acts there as y R_q plus the zero-root
projection of the old tail. The zero-root projection of R_b is R_b-R_q when
b<q, and zero when b≥q. Indeed R_b-R_q in the first case is Kirchhoff with zero
root incoming current and supported on the q-cut; R_q and, in the second
case, the restriction of R_b have constant values on each q-level and are
orthogonal to zero-root Kirchhoff currents. The tail pairing is exactly

    B(R_b,R_c) = max(b,c)/(max(b,c)-1).

Thus finite trie + finite rational tail weights is closed under the exact
operations. Transport is implemented by conjugating every cut by the
remaining longitudinal translations. The scripts cross-check precursor
orthonormality, initial forward-bank orthogonality and the known first
full-cut projections.

## All finite horizons: four actual escape probes (analytic carrier argument)

Let U denote the span of any finite subset of positive-delay precursor
slots and S the span of the four normalized binary
Haar waves at 0, 1, 00 and 01. The sum P of the two original cuts maps U into S.
For this, the pre-transport nonbinary anchors in the actual word are
00, 10, 000, 010. Every binary Haar mode of depth at least three is, for each
of these cuts, in a nested or an edge-disjoint cone; it picks up only a sign.
The same is true of depth-two modes 10 and 11. The first translation prepends
a zero. Each converter fixes binary Haar modes other than its seed at 00.
The five-reflection gate has only the base and the cut at 00; the modes under
consideration again see only signs. The second translation prepends another
zero. Thus these spectator modes subsequently move to distinct deeper
binary Haar modes. They have no positive-slot readout: the only potentially
relevant side mouth at depth four is 0001, not the images 0010 or 0011; the
main mouth has vanishing binary shadow. The original cuts are complete
binary sectors and drop the root contrast. This proves P(U)⊆S and P|U=P_S|U.

Take escape probes y=A^(-t)e_w for (t,w)=(1,000),(1,001),(1,0000),(2,0000).
They are orthonormal: equal-time probes are distinct Haar modes; across the
two times, A advances the depth-three or -four witnesses to depth at least
five, orthogonal to the depth-four witness. They are in U⊥. At an earlier
positive sample, pair e_w against the forward mouth orbit, and afterward
use the signed binary advancement. The main mouth orbit has zero binary
shadow and the side orbit is at words 0^(2k+3)1; none of the relevant words
coincide.

The matrix M of their pairings against S, computed with the same exact
word evaluator, is the following integer matrix divided by 6377292:

    [ -616896   1709424   -447120   2161728 ]
    [ 1329696   2239488   -524880    761076 ]
    [ 1443420    131220   4408992  -1574640 ]
    [ -883319    209774    -70230  -1799952 ]

The exact leading minors of 25 times the unscaled Gram minus 6377292² I
are positive (exact rational/integer Python comparison). Therefore MᵀM > I/25. Since
the witness space is orthogonal to U, finite Bessel on the union of both
orthonormal families gives a norm-squared bound of 24/25 for projection
onto U of vectors from S. The adjoint has the same bound, so the joint
cut-dark Gram on every finite precursor subset satisfies G ≥ I/25. No
projection onto an infinite record span is needed in this estimate. This gives full rank and initial energy at most
25 Σ f_i² for any specified finite signed samples in this model. It does
not assert that unspecified later slots are zero, that a preparation is
physically selected, or that a single event occurs.

## Forward bank

The binary side bank is entirely inside the original left cut. The
converted main bank has zero binary shadow: for the two conjugated
unit reflection axes of the converter, the overlaps with the seed are
3/4 and 1/2 and the mutual overlap is 5/12. The post-conversion seed
coefficient is 1−2(3/4)²−2(1/2)²+4(3/4)(1/2)(5/12)=0. The whole-base
shadow is on that one seed line by the native packet-shadow theorem.
Thus the common dark projector D annihilates the side bank and fixes the
main bank. Every positive precursor is already bank-dark, so its
D-image remains bank-dark by self-adjointness. Adding initial bank
darkness does not change the Gram or the constructive energy optimizer.

## Reproduce the rational comparison and arithmetic certificates

    python3 EXACT_HORIZON.py 2 3
    python3 EXACT_HORIZON.py 8 2
    python3 ESCAPE_CERT.py

The upstream GramCertificate.lean and VERIFY_HORIZON.sh are not retained
in this native project. No kernel-level arithmetic certificate is asserted.
The second command is an independent larger finite check, not an input
to the all-horizon estimate.
