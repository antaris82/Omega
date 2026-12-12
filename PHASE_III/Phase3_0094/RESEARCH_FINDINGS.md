# Research findings — Phase 3.0094

## Evidence boundary

The Phase 3.0093 host patch and registry substitution were applied. All 1,935 host-baseline source hashes match. The forty integrated 3.0092 declarations and twenty-one corrected isolated 3.0093 declarations retain their host profiles. The latter are configured for integration, not asserted to have passed that integration. Twelve new public declarations in three modules are static candidates outside Lake. No local Lean executable is available.

## Cylinder tower

CylinderTowerMask uses G383 (omegaCylinderTowerMean), G398 (omegaCylinderLevelMean_restrict), Phase3_0092.HaarTailCarrier and Phase3_0093.CylinderMask. It proposes nesting of low-depth masks and equality of the low mask of a level-(j+n) Haar analysis with the level-n Haar analysis of j recursive cylinder means. No new carrier or completion is introduced. Equality is on FinPot.Eqv, not on all completed boundary functions.

## Adaptive Green budget

Use the existing OmegaCylinderDatum (G359), its atom/split recursion, and actual Green density increment (G695/G696 and Phase3_0093.AdaptiveGreenBlock). For uniform q-ary cylinder masses, put mu(w)=q^(-depth(w)). The scaled kernel increment has entries q-1 on the same child and -1 on different children. Its weighted squared block norm is (q-1)*mu(w)^2. The local balance is gain + q*sum(child masses squared) = q*mu(w)^2. Structural induction over OmegaCylinderDatum yields gainSum + q*collisionSum = q*mu(root)^2. The six candidates implement precisely that finite balance. The atom values are irrelevant to this operator budget.

For q>=2 and root mass one, the mathematical HS identification uses an additional fact: distinct increments have disjoint or nested support; in the nested case the earlier kernel is constant on the later support, and the later block has weighted mean zero. Thus increments are orthogonal. On a common uniform depth L refining the adaptive cut F, with G=scaled density/(q-1), the squared residual norm is q/(q-1)^2*(sum_{u in F}mu(u)^2-q^(-L)). The infinite residual formula follows in the classical HS completion if the operator identification is established. This orthogonality and completion are not new Lean theorems. Exact finite matrix tests directly sum squared entries and cross terms, independently of spectral counting.

Nonuniform masses (1/2,1/3,1/6) for q=3 give actual unscaled block norm 13/24 versus an invalid uniform telescope prediction 11/24. Do not extend the uniform formula to general weighted networks. A different weighted kernel and normalization require independent construction.

## Haar coordinate trace

HaarCoordinateTrace reads actual inverse spectral contrast modes at shifted child coordinates, using the existing pivot basis. The resulting block matrix on COp b (q=b+1) is rate^{-1} times the identity. Its coordinate trace is b/rate. Applying the existing TraceTransport theorem to each block yields invariance under blockwise coordinate changes with VU=I. These four declarations are candidates. This does not yet prove invariance for arbitrary cross-block changes on the full finite carrier, or identify an infinite trace-class operator. The unnormalized contrast basis is not an orthonormal basis; the trace does not require orthonormality, but the HS norm calculation does require the actual mass pairing.

## Dynamics and retained obligations

For Cayley parameter K (full physical step h=2K), define S=K^2*lambda. Two half steps have Cayley parameter k=K/2, s=k^2*lambda=S/4. The squared relative doubling defect is 4*S^3/((1+S)*(4+S)^2) = 16*s^3/((1+4*s)*(1+s)^2). These are the same comparison, not two different errors. The host-corrected proof is retained. DynamicSchur contains ring identities, not a fully instantiated matrix Schur theorem. Actual network-data instantiation, matrix Schur, completed L2 tail, complete Haar trace and dyadic evolution remain open. No physical time law follows.

## Reproduction and resource hygiene

EXACT_CHECK.py records 1,570 exact rational model assertions; it is not kernel evidence. CERTIFICATE_PREFLIGHT.py counts expanded PE monomials for a restricted syntax, and uses 512 as a conservative review threshold, not a kernel resource bound. The corrected wave certificates count 192, 84, 80 and 92; the new mass certificate counts 4. Historical host logs and schema keys are retained in their original form. New documentation and modified tool-generated prose are English.
