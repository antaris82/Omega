# CNNA: Primitive history capacity

This addresses the 3.0181 question on a single fixed global Ω-Response carrier, with a fixed regional projector P and no added operation class. Here “history” means the full regional vector after every letter, not merely regional energies and not just the final vector.

## Native results

1. Every fixed primitive reflection word admits exact crossing marks from the actual R251 cut geometry. Two preparations with the same initial regional vector and the same list of at most one scalar probe per crossing have the same **entire** regional history. The probes are pulled back to the initial carrier through the earlier reflections; no probe is added for a noncrossing step. This extends the stock endpoint-only directed bound in DirectedWordSupport. The code formulates the factorization as equality of fibers, without choosing inverse images of data.
2. For a single crossed cell with middle eigenvalue λ, the actual transverse vector is initially dark and its signed amplitude t produces the regional vector 2t(1−λ)λη in one reflection. The native statement is checked for all paths of this family.
3. For pairwise edge-disjoint partner cuts, the new regional contribution at a crossed step is exactly the original scalar profile pairing times its regional ancestor mode, with an alternating sign from earlier reflections. This is verified on the named carrier, not an independence assumption. The code also checks the residual Gram identity, orthogonality of raw disjoint profiles, and the binary–ternary raw profile energy 1/8.

For an initially dark d-dimensional linear input space, the native fiber theorem implies analytically that fewer than d crossings leave a nonzero kernel. For reconstruction of vectors on the unit ball (energy norm), no decoder, even a nonlinear one, then has worst-case error below one: opposite unit vectors in that kernel produce identical data. This is about signed vector reconstruction; for distinct rays one can instead use two orthogonal kernel vectors if the dimension deficit is at least two.

## Sharp attainment for an explicit family (analytic finite-frame proof)

Fix **one** binary base sector, at any fixed anchor. For any d≥1 choose d different binary words of a common depth k≥1 with 2^k≥d. Use their actual ternary partner cuts Q_i. They are pairwise edge-disjoint, and each crosses P by R251. Denote the raw R249 partner profiles by Π_i, the regional ancestor vectors by η_i and the initial dark vectors by h_i=(I−P)Π_i. These are native modes. Put C=1/8. The verified identities give

    <Π_i,Π_j> = C δ_ij,   PΠ_i = Cη_i,
    Gram(h) = C I − C² Gram(η).

To control the collective term, expand η using r249_eta_cons. At a binary vertex the two normalized R249 evaluation vectors have opposite signs. At distance s upstream from the terminal parent level, the coefficient of an ancestor contrast is 2^(−s) times a signed sum of at most 2^(s+1) input coefficients. At each fixed level the coefficient groups are disjoint. Cauchy–Schwarz bounds the contribution to the synthesis energy at that level by 2^(1−s) times the squared coefficient norm. Orthogonality of distinct Haar blocks therefore gives Gram(η) ≤ 4I. It follows that

    Gram(h) ≥ (1/8 − 4/64) I = I/16.

Thus the h_i really span a d-dimensional dark input space V_d. No mutual orthogonality of the h_i is assumed.

The full depth-k layer gives a sharper bound. Regard the signed sums as rows in the space of leaf coefficients. Rows at incomparable vertices have disjoint support; for nested vertices the shallower row is constant on the support of the deeper row, whose sum is zero. The rows are therefore orthogonal even across levels. Their squared norms are 2^(1−s), with multiplicity 2^(k−1−s), for s=0,…,k−1. The constant leaf row spans their common kernel. Hence Gram(η) for the full layer has norm exactly 2, and Gram(h) has minimum eigenvalue exactly 3/32. Every subfamily inherits Gram(h) ≥ (3/32)I by restriction. In particular the preceding 1/16 bound is conservative.

Now apply each of the d partner reflections once. With the convention R_i=2Q_i−I and v_j the regional vector after j letters, the native disjoint innovation lemma gives

    v_j + v_(j−1) = 2(−1)^(j−1) <Π_j,x> η_j.

The coefficient <Π_j,x> equals <h_j,x> on V_d. Each is recovered from the two consecutive regional vectors since ||η_j||≥1. Solving the positive Gram system then recovers x. The coefficient list has squared norm at least ||x||²/16 on V_d. The map from the history to consecutive sums has norm at most two and v_0=0, so the complete history has norm at least ||x||/4 on V_d. The inverse on consistent data has norm at most four by the conservative estimate, or √(32/3) using the full-layer refinement. The word uses exactly d distinct crossing reflections, without padding. Together with the lower bound this proves optimality for **these** V_d. It is not a uniform synthesis theorem for arbitrary prescribed dark spaces, nor does it establish optimality with only endpoint access or population data.

The finite-frame bound and the all-d optimum remain analytic; the detached Lean file verifies the fiber bound and the operator/Gram equations used in that argument. The rational check exercises all words at depths 1 through 6; it is not the proof.

## Verification

Targeted kernel compilation with Lean 4.35.0 against the SHA-verified 3.0177 archive. The dependency build reused 973 byte-matched module sources and rebuilt 12 modules. New public declarations audited; only propext and Quot.sound, or no axioms. The 3.0181 report was read; its full archive was not available. No full build or 3.0181 integration is claimed.
