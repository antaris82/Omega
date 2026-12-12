# CNNA independent review: no persistent signed contrast from a fixed effect on the existing port

## Baseline and question

This result concerns the actual Ω Response carrier and the existing binary–ternary step \(U=\texttt{ffRecordMixedStep}\), with empty apparatus and pure inlet alternatives. In the earlier homometric construction two source lists \([a,b,-a]\) and \([a,-b,-a]\) agree on the entire stationary autocorrelation profile. They nevertheless give zero versus a nonzero amplitude in a specific outgoing slot. The new question is whether *any* fixed bounded positive effect can turn this difference into a persistent ordered contrast, even without limiting its geometric extent.

## Native boundary identity

Write \(z_n=U^nY_2\), where \(Y_j\) is the native inlet age mode. The verified inlet relations \(UY_2=Y_1\) and \(UY_1=Y_0\) give the two evolving states \(x_\pm(n)=a(z_{n+2}-z_n)\pm b z_{n+1}\). For a single fixed symmetric bilinear readout \(Q\), with score \(Q(x,x)\), let \(\Delta_n=Q(x_+(n),x_+(n))-Q(x_-(n),x_-(n))\). Then
\[
  \Delta_n=T_{n+1}-T_n,\qquad
  T_n=4ab\,Q(z_n,z_{n+1}).
\]
The accumulated signed contrast in any consecutive window of \(N\) rounds is exactly \(T_{j+N}-T_j\). This is a finite identity, not a Fourier or weak-limit argument. The Lean module also proves that bounded endpoint differences contradict an eventual strictly positive uniform margin. A native constructor instantiates the result with any existing Ω cut projection; the general theorem is not restricted to such cuts or to translation-invariant reads. The exact zero/nonzero marked-slot pair is separately certified on the same carrier.

The three-slot identity carries over to every fixed linear continuation that retains the same inlet delay relations, without relying on what happens after the source reaches the mouth. The generic version is proved for any trajectory on this carrier. Thus adding a passive storage stage to the same itinerary does not by itself establish a permanent quadratic classifier of these two preparations.

## Analytic quantitative corollary

For a positive contraction \(0\le E\le I\), take \(Q(u,v)=\langle u,Ev\rangle\) (its real symmetric part in a complex representation). The two adjacent orbit vectors are orthonormal, as checked natively. Consequently their off-diagonal matrix element is at most \(1/2\) in absolute value: the two normalized sums and differences of the vectors each have an effect weight in \([0,1]\), and the difference of those weights is \(2Q(u,v)\). Thus
\[
  \left|\frac{1}{N}\sum_{n=j}^{j+N-1}\Delta_n\right|
  \le \frac{4|ab|}{N}.
\]
This bound is sharp for arbitrary comparison effects and any fixed horizon \(N\ge2\). The orbit vectors are mutually orthogonal: by isometry, compare \(Y_2\) with its positive translates, which first pass \(Y_1,Y_0\), then remain in mouth/reserve/outlet modes orthogonal to the inlet. A rank-two comparison projector onto the starting pair's difference and the ending pair's sum saturates the bound (up to orientation). This projector may depend on the chosen horizon; neither primitive synthesis nor availability as a physical regional effect is asserted. The exact rational script checks 1,272 finite cases, including saturation. The scale bound and saturation are analytic and rational checks, not a new native operator-norm theorem.

## Interpretation and next test

A fixed positive readout, even with unlimited support, cannot stay uniformly higher for the same branch at all sufficiently late rounds under the tested empty-apparatus dynamics. This does not imply pointwise convergence, loss of a running observation history, or failure of a moving readout. It does not exclude nonlinear decisions on a family of scores, other sources, a common nonzero ready/reference state, or an active register coupling that breaks the delay-only representation. No event rule or DRP follows.

The constructive target now has a specific test: connect the genuine outlet with a protected register via a fixed active coupling, and show exactly which hypothesis of this boundary identity the resulting preparation or evolution no longer satisfies. An enlarged *readout* alone, even an effect with infinite support, does not answer that test.

## Verification

Detached Lean 4.35.0 target on the 3.0177 source baseline plus named native staged dependencies; no production merge or full Lake build. See separate axiom audit.
