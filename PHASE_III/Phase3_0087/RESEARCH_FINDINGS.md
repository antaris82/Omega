# Phase 3.0087 — Named radial flow continuation of finite Galerkin residuals

## Evidence and scope

Host 3.0086 integrated the 20 declarations of Phase 3.0085 (N20/T305/V683; 16 premise records, 89 binders, 14 public records). The 21 declarations of Phase 3.0086 are isolated kernel-checked with propext and Quot.sound after the single line-preserving notation correction. The actual host baseline covers 1,906 modules. The latest host archive has 96 manifest entries. The corrected modules are configured for integration; the new 44 public declarations in five modules are static candidates outside Lake. No local Lean executable, no new local kernel check. Gate NOT_READY.

## Reuse and construction

The prior proposed Haar analysis of frontier boundary values is not necessary for uniform regular continuation. It would remain relevant for independent general boundary data. G432 and Phase 3.0076–3.0078 already supply an explicit named radial limit at any chosen actual primitive node. Phase 3.0083 supplies support, incoming coordinate, normal annihilation and the annihilator splitting on the actual named carrier. Rather than build a new limit from frontier data, scale and add finitely many of these already named limits.

Fix the canonical selected q-ary sector at an actual node v, q >= 2. In Lean this is `omegaSelectedChildIndices (TreeN.succ b)` with word alphabet `Child (TreeN.succ (TreeN.succ b))`; q as a rational is `omegaNoteArity (TreeN.succ b)`. Put r=1/q, k=1-r. Let I_v be the positive incoming edge unit, C_v=-I_v, L_v the existing radial projection, R_v=C_v-L_v. The existing theorems establish E(R_v)=k, incoming coordinate -k, outgoing coordinates -k r^m at relative edge depth m>=1, and annihilation of all selected normals. The named unit flow W_v=-R_v/k thus has incoming coordinate 1, outgoing coordinates r^m, and energy 1/k. The outgoing tail T_v=W_v-I_v has incoming coordinate zero. Its energy is 1/k-1=1/(q-1), since <W_v,I_v>=1. All operations here are existing named carrier operations; no general completion or choice of quotient representative is invoked. The normalization is forced by the prescribed incoming value, not by a physical assumption. A unary sector cannot continue a nonzero unit flow with finite energy.

## Finite frontier continuation

Use the cut F_n consisting of the incoming edge and selected edges whose source word has depth < n. The frontier contains words of depth n. Let U be supported on F_n and have zero pairing with every selected normal at word depth < n. At each frontier word w let a_w be its incoming coordinate. Define

    T = sum_{|w|=n} a_w T_{node(w)},
    W_ext = U + T.

Same-depth distinct word cones are disjoint by G440 suffix comparability and additivity of word depth. The incoming edge of a tail is removed, so tails of different frontier roots are orthogonal; every tail vanishes on F_n. Existing G592 single-edge pairing and G593 coordinates suffice for disjoint-coordinate orthogonality. Existing finite linear sum/orthogonal-coefficient infrastructure gives

    E(T)=sum_{|w|=n} a_w^2 (1/k-1).

The continuation agrees with U on the entire cut, not only its boundary. Tail pairing with the selected normal at u equals delta_{wu}: at its own root subtracting I_v from the balanced unit flow removes the negative incoming contribution; at strict descendants the removed incoming edge is outside their normal shell; outside the cone every relevant tail coordinate is zero. At depth n, the original finite flow has pairing -a_w because its outgoing edges are zero. At deeper vertices both original incoming and outgoing coordinates are zero. Thus the continuation is globally normal-annihilating on the selected sector, including the case n=0. It is supported there because local selected words concatenate to selected words of the main sector. This is a finite sum of actual named radial objects, not a new unproved limit principle.

The candidate modules `RadialFlowTail`, `FrontierFlow`, `FrontierBalance` and `CutFlowContinuation` implement this construction and these identities. The term `p3ckFrontierExtension` is defined for all inputs; balance is proved only under the explicit cut-support and interior balance premises, not for arbitrary unbalanced inputs. All five modules require host elaboration and kernel verification.

## Connection to the exact finite real Galerkin projector

Write Q_N for `p3cjRealProject p root (TreeN.succ b) N`, whose finite span consists of all selected normal centers through depth N; its arity parameter differs by one successor from the radial parameter b. Use n=N+1, so that the cut F_n contains all their incident edges, including at the root and the last selected layer. For arbitrary named input X put X_n=the existing edge projection onto F_n, V_N=Q_N X_n and U=X_n-V_N. The support of each normal shell in F_n follows from the actual word depths, and the exact real normal equation supplies interior balance. `GalerkinCutFlow` constructs the named W_ext and proves candidate support and annihilation; it then uses the existing `p3cg_annihilator_split` and self-adjointness of P to prove

    P X = 0 and <X,R>=0 imply <X,W_ext>=0,

where P is the existing `omegaHaarCompletion_reminimize` for the same selected anchor and R is the radial residual at the main root. The input X itself need not have rational coefficients. No total infinite projector is assumed. The kernel status of all these new statements is pending.

## Mathematical quantitative bound, not yet a Lean theorem

Suppose X is sector-supported, P X=0 and <X,R>=0. Let Z=X-X_n, U=X_n-V_N and T=W_ext-U. All terms are actual named objects in the preceding construction. X_n and V_N are supported on F_n, whereas Z and T vanish on that cut. Thus E(X-V_N)=E(Z)+E(U). Orthogonality of U to V_N follows from the finite normal equation. Consequently

    <X,U>=E(U),   <X,T>=<Z,T>,   0=<X,W_ext>=E(U)+<Z,T>.

The incoming edges of frontier vertices are distinct members of F_n. Hence

    E(T)=sum_w a_w^2/(q-1) <= E(U)/(q-1).

Cauchy-Schwarz yields E(U)^2 <= E(Z) E(T) <= E(Z) E(U)/(q-1). If E(U)>0, divide by it; if E(U)=0 the desired inequality already holds. A constructive real-order proof can instead use `TreeR.le_of_not_lt`: an alleged strict reverse inequality gives E(U)>0 and contradicts the squared inequality by positive multiplication. Therefore

    E(X-Q_N X) <= E(X-V_N) = E(Z)+E(U) <= q/(q-1) E(X-X_n).

The first inequality is the exact finite best approximation because V_N lies in the same finite span. In fact Q_N X=Q_N X_n by equality of the finite normal sources, so equality holds in the first step; that additional formal identification is not required for the bound.

The candidate modules implement the constructive named continuation, but the frontier incoming-edge sum comparison, scalar conversion to 1/(q-1), Cauchy-Schwarz cancellation and final inequality are not yet formalised. The proof uses the existing r61C Haar Cauchy-Schwarz, `SComplex.sumRL_le_of_subset`, G593 and `p3cj_real_project_best`. The bound does NOT hold for arbitrary sector-supported X: take X=R. Its finite normal projections are zero, energy k>0, and exterior energy k*r^(n+1) tends to zero. This also shows that P X=0 alone is insufficient. The q=1 case has no uniform finite-energy nonzero continuation.

For named data A representing X, `p3cg_named_sector_cut_error` gives the explicit exterior modulus. Since q/(q-1)<=2, choose the exterior tolerance eps(k)/2 (one successor if the actual dyadic eps identity is used), then n at least the supplied depth bound, and Q_N with n=N+1. The conclusion is strong convergence to X on the supported double annihilator, not all X. Turning this proof into membership in `P3ccSectorClosure` also requires a concrete rational movement sequence; the real finite projections alone do not provide such a sequence. Use named source approximation and coercivity (or rational approximation of each named coefficient) with depth-dependent tolerance, then the existing finite potential-to-move representation. The full constructive kernel decomposition and global infinite projection remain open.

## Exact counterchecks

`EXACT_CHECK.py` computes finite edge-coordinate models using Fraction, independent tree elimination, and analytic geometric remainders for the infinite tails. It checks q=2,3,4, N=0,1,2, arbitrary rational finite cut inputs, finite normal sums for the double annihilator, local delta pairings, disjoint supports, retained cut, balanced extensions, energy identities and inequality; it also checks the radial counterexample and unary obstruction. 33,096 assertions pass. This is not a Lean execution or an independent validation of arbitrary real named completion.

## Open connections

No new thread: extend the existing sector/Hilbert/Galerkin thread and retain the LocalStar bridge. General arbitrary label-set cross pairing, information reconstruction, Rev48, T19 bilateral/global, N6 literal k=0, B4, Sigma1, SequenceLifting and Fan remain open. No new physical inference, no arithmetic or completeness axiom, no global selection of arity.
