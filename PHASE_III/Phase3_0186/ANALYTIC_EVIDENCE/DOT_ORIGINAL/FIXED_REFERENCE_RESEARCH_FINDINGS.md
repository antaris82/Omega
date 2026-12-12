# CNNA independent review: a stationary ready state is not a permanent phase reference

The empty-apparatus telescoping result left a positive option: the same nonzero apparatus preparation could be added to both source alternatives. This review tests exactly what the common state would have to contribute.

## Native results

Use the actual \(\Omega\) Response carrier, the same \(U=\texttt{ffRecordMixedStep}\), and \(z_j=U^jY_2\). The complete forward orbit is orthonormal. The proof uses arbitrarily deep inverse *precursors* \(Y_{n+2}\) in the actual inlet, not an infinite-tail or Fourier assumption. For an interval of \(N\) rounds, the native energy of \(V_{j,N}=\sum_{n=j}^{j+N-1}z_{n+1}\) is exactly \(N\).

Prepare the same \(r\) on both sides, with \(Ur=r\); no change of law or reset. Under the existing step the two states are \(r+a(z_{n+2}-z_n)\pm b z_{n+1}\). For a fixed symmetric bilinear readout \(Q\), with score \(Q(x,x)\), their signed contrast satisfies the exact kernel identity
\[
  \sum_{n=j}^{j+N-1}\Delta_n
  = T_{j+N}-T_j +4bQ(r,V_{j,N}),
  \qquad T_n=4abQ(z_n,z_{n+1}).
\]
The term due to \(r\) is specifically coherent interference, not energy amplification. The kernel also verifies the pointwise matching criterion for a reference that is allowed to move: if the adjacent source correlations agree at two successive ages and \(Q(r_n,z_{n+1})=\eta\), then the new contrast is exactly \(4b\eta\).

## Analytic obstruction for a static reference

In the compatible Hilbert interpretation let \(Q(x,y)=\operatorname{Re}\langle x,Ey\rangle\) with \(0\le E\le I\). Invariance of \(r\) and pair preservation of \(U\) give the same coefficient \(\langle r,z_n\rangle\) for every \(n\). Bessel's inequality forces that coefficient to vanish; a fixed state need not be assumed orthogonal in advance. The starting alternatives therefore have equal total energy as well. Orthogonality of \(r\) and \(V_{j,N}\) gives \(|Q(r,V_{j,N})|\le\|r\|\sqrt{N}/2\) by evaluating the positive effect on their normalized sums and differences. The earlier bound gives \(|T_{j+N}-T_j|\le4|ab|\). Thus
\[
  \left|\frac1N\sum_{n=j}^{j+N-1}\Delta_n\right|
  \le \frac{4|ab|}{N}+\frac{2|b|\|r\|}{\sqrt N}.
\]
The static reference can slow the loss of averaged contrast, but cannot supply a permanent uniform margin for any fixed positive effect, even an effect of infinite support. The reference term alone can attain the \(N^{-1/2}\) rate with a comparison projector tailored to the horizon. For a fixed effect, its individual cross coefficients against the orthonormal orbit also tend to zero. This last analysis is not a new native operator-norm theorem. It does not exclude temporary discrimination or other forms of preparation.

## Positive comparator and native proof obligation

Two mutually orthogonal synchronized traces would suffice. On the sum of their spans use the fixed orthogonal projector onto the diagonal spanned by the normalized sums of matched modes. It has zero adjacent correlations within the source trace and pairs a unit reference \(r_n\) with \(z_{n+1}\) at coefficient \(1/2\), giving the same signed contrast \(2b\) each round. The orthogonal direct-sum calculation assumes no independent tensor factors and no event rule. However, the second synchronized trace and the diagonal readout have **not** been realized as primitive \(\Omega\) operations for this port. Neither a fixed finite geometric aperture nor a ready-state energy amplifier is claimed. The next positive test is to derive those two operations together from the actual protected register or an independent native side channel.

The Python check verifies 134 exact fixed-reference and comparator cases. Lean 4.35.0 target and axiom audit use the 3.0177 source baseline plus named native staged dependencies. No production merge or full Lake build.
