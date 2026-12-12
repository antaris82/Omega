# Phase 3.0088 — Quantitative Galerkin density and supported kernel decomposition

## Evidence and scope

Host 3.0087 integrated 21 declarations from 3.0086 and checked all 44 declarations of 3.0087 without a patch. The exact graph increment N21/T305/V622 and scoped premises are retained. The next 34 declarations in three modules are **static candidates**. No local kernel check is claimed.

## Derived estimate

Let q=b+2, k=1-1/q, c=1/(q-1)=1/k-1. Let P be the existing anchor reminimizer, R=C-L the radial residual, Q_N the finite real Galerkin projector, Y the edge cut of X at depth N+1, U=Y-Q_NY, Z=X-Y. The tail T is the 3.0087 continuation of the front incoming values of U. The incoming edges are distinct, so the exact energy LUB bounds their finite sum of squares by E(U). The confirmed tail energy identity yields E(T)<=c E(U). For P X=0 and pair(X,R)=0, the continued flow U+T is orthogonal to X. Cut support and finite Galerkin orthogonality give E(U)=-pair(Z,T). Cauchy–Schwarz gives E(U)^2<=c E(Z) E(U); positivity/cancellation (including zero) yields E(U)<=c E(Z). Pythagoras and best approximation then give E(X-Q_NX)<=(1+c)E(Z)<=2E(Z). Support of X is **not** needed for this estimate; it is needed for the sector cut to approximate X. The radial residual is a counterexample without the radial orthogonality premise.

## Named modulus and rational witnesses

For named A representing X, use depthAt(k)=p3cgNamedSectorModulus p root A (succ k). The cut error is at most eps(succ k) for N>=depthAt(k); doubling gives eps(k). For the actual sequential movement closure, real Galerkin convergence alone is insufficient. Use the existing G507/G545 rational truncation at j=k+2, mapped by r163FiniteRationalCompletion to Y_j with squared error at most eps(j). At N=depthAt(j), stability of Q_N gives squared distance Q_N Y_j to Q_N X at most eps(j). Rational edge coordinates give the rational normal source by p3ciRationalNormalSource; the root-grounded solver and p3chFiniteMoves produce a concrete rational movement list. The real and rational projections agree. The squared triangle inequality bounds the movement error by 4 eps(j)=eps(k). This avoids a new coefficient-error theorem, representative selection for a data-valued map, or a completeness axiom.

## Supported decomposition

For the canonical selected sector, the candidate closure characterization is V={X supported in the sector, P X=0, pair(X,R)=0}. Forward direction reuses 3.0078/81/83; reverse direction uses the rational witnesses above. Put B X=pair(X,R) R/k and V(X)=X-PX-BX. The positive radial energy k and P R=0 imply the three components are mutually orthogonal for supported inputs. Thus the supported carrier splits into V, the radial line, and the image of P. Within the supported kernel of P, V has codimension one (not in the entire sector). No total ambient-sector support projection is asserted. Uniqueness follows mathematically from orthogonality and definiteness; no extra formal uniqueness theorem is claimed. The candidate definitions are total on the named carrier, while closure membership requires support. The unary case q=1 is not covered; arbitrary fixed label sets are not yet generalized.

## Formal scope and remaining work

GalerkinEstimate (10), NamedGalerkinDensity (13), SectorKernelDecomposition (11): all candidate declarations have source anchors, explicit axiom queries and pending host verification. Reuse actual LocalStar/GlobalOmega bridge and prior projection laws. No retrospective refactor of the confirmed redundant argument in p3ck_disjoint_coordinate_pair. No new mathematical thread. Cross pairing, Rev48, T19, and quantitative componentwise-source error transfer remain open. After host confirmation, derive convergence to V(X) for arbitrary supported X by annihilation of P X and B X by Q_N, and prove the resulting projector laws. Do not equate this with general completeness.

## Local validation

1,905 exact model assertions passed and were reproduced byte-for-byte; the 3.0087 exact check also reproduced byte-for-byte (33,096). The current snapshot, source/anchor checks, knowledge projection, endpoint checks, Phase II manifest, consolidation and incremental plan passed. The combined CLEAN_VERIFY and separate historical-prefix chain validation were interrupted by the execution limit; no full local PASS is asserted. All 79 indexed chain records are retained; the current exact append is validated. The previous host run has 11 PASS; host verification of this new delivery remains pending.
