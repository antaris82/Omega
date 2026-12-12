# Controlled joint write and retention on Ω Response

Baseline: CNNA 3.0170 Joint Composition, archive SHA-256
`eebb017c9b81e22cb488cdedacfec78e0d2f8d492b0c31028284fc10e5f14a7e`.

## Native evidence

The original 3.0170 composition module did not elaborate: four goals remained in three proofs, all due to reductions of concrete Bool conditionals. The source copy in this delivery fixes these proofs without changing any statement or computational definition. It passes in Lean 4.35.0 along with four additional composition endpoints. The exact proof diff against the published archive is included. This is a detached named-carrier check, not a production edit or full build.

The actual controlled exchange has an exact write and erase law. With the same fixed readout initially dark, one exchange for the selected defect label writes that label into its adjacent layer while an exchange for a different label passes it. Two different exchanges retain either selected label through the gate sequence. Two exchanges for the same selected label restore the initial dark readout. The exchanges are algebraic rank-one modifications built using actual Response dyads; they are not certified finite primitive reflection words.

A separate native module reuses the TreeN iteration from Phase 3.0105. If the probe x is unit and initially dark under an actual sector projection P, then for any pair-preserving step U,

    <U^i x, U^(i+d) y> = <x, (I-P) U^d y>,
    |<U^i x, U^(i+d) y>|² <= ||(I-P) U^d y||².

The bound includes an actual primitive-word specialization, works for two unrelated preparations x and y, and has no dimension, inverse, completion, or infinite sum premise. The zero-leakage consequence overlaps an existing Phase 3.0133 result (`p3dot_capture_word_orth`); the exact residual and quantitative version are the new endpoints. All 20 endpoint axiom profiles are [propext, Quot.sound]. There is no Mathlib or classical choice in these checks.

## Analytical retention bounds

In the compatible Hilbert realization let x=y be unit and dark, P an orthogonal projection of rank r, and x_k=U^k x. If P reads all energy at ages 1 through N, these N states are orthonormal, hence N<=r. If the lost energy at age d is ε_d, then the native pair bound gives

    (Σ_(k=1)^N ||P x_k||²)^2
    <= r [N + 2 Σ_(d=1)^(N-1) (N-d) ε_d].

Indeed, for A=Σ_k |x_k><x_k|, apply Hilbert–Schmidt Cauchy–Schwarz to Tr(PA), and expand Tr(A²). A permanent exact record can have a fixed infinite-rank readout: its microscopic state must wander, not necessarily its readout region. This is why the analytic 3.0170 parity projection does not contradict the finite-rank obstruction.

For reversible U the long-run rank ceiling is sharper:

    lim_(N→∞) (1/N) Σ_(k=1)^N ||P U^k x||² <= r/(r+1).

Proof. Use the spectral resolution of the unitary U, or the complexification of a real orthogonal U. Let z_j be the nonzero projections of x onto distinct eigenspaces, a_j=||z_j||², e_j=z_j/||z_j|| and b_j=||P e_j||². For each of the finitely many unit detectors spanning P, the averaged square of the relevant spectral Fourier coefficient tends to the sum over its atoms: expand the square as a double spectral-measure integral; the average of (λ conjugate(μ))^k on the circle, converges to the diagonal indicator and is bounded by one. Summing over detectors gives the averaged readout Σ_j a_j b_j. Since x is unit and orthogonal to the range of P, a_j+b_j<=1. Also Σ_j a_j<=1 and Σ_j b_j<=r. The elementary identity (r² a+b)(a+b)-(r+1)²ab=(ra-b)² gives the claimed upper bound. An (r+1)-cycle starting in the one unread slot attains it in linear algebra; this is not claimed to be an actual Ω optimum construction. For example, a fixed rank-one readout can record a unit initially dark state with at most half its energy on long-run average. This does not exclude long but finite retention or nonzero background.

## Open boundary

The corrected Lean composition registers and erases under the fixed finite dyad gate. The transport plus infinite parity readout described in 3.0170 remains an analytical construction; the signal label and pointer travel together. The delayed-inlet family obtained by negative even translation is conditional on those layer and transport identities and has not been natively audited here. Likewise the proposed one-primitive-reflection phase flip on the older four-Haar encoding is a separate, unaudited candidate, not primitive synthesis of the 3.0170 gate. No separate signal exit, weak trigger using stored energy, uniquely selected preparation, stationary DRP rate, or single event follows.
