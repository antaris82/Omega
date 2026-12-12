# Phase 3.0092 — Adaptive resolution, weighted response and wave evolution

## Scope and evidence

The release incorporates the corrected Phase3_0091 source into the configured Lake inventory. It is not a new successful integrated host build. The host of 3.0091 confirmed the ten Phase3_0090 declarations in production and 44 Phase3_0091 candidates after a three-file, eleven-line patch. The six classical declarations were independently checked outside Lake. The original host artifacts are preserved byte-for-byte; their historical German text and machine labels are not editorially altered. New reports and user-facing diagnostics are English.

Dot's two supplied Lean files are adopted as candidates; their mathematical bodies are unchanged, with the axiom census expanded to include the public definitions. Dot reports eight isolated theorem checks, not a check of the expanded census or this integrated source tree. No local Lean executable is available. All new or imported Phase3_0092 declarations are subject to the same fail-closed host audit. The original Dot archives and source body hashes are recorded in DOT_EVIDENCE/SOURCE_PROVENANCE.tsv. No new kernel graph edges are inferred from imports.

## A. Logical strength of the actual gradient map

The named gradient map `p3coNamedGradient p` into `r29SquareGradient` is injective by the 3.0091 result. If it is surjective, take any pinned bounded-energy carrier U and a preimage X of `r29GradientOf p U`. The injectivity in G749 gives `omegaHaarNamedEnergyCompletion_pinned p X = U`. G744 `r26HaarRepresentable_iff_names_locatedTail` then gives tail tightness for every such U; G746 `r27LPO_of_pinnedTailTight` derives LPO. This necessary direction requires neither ChoiceNN nor a new axiom. Under ChoiceNN the prior sufficient direction yields an equivalence with LPO, for each fixed anchor p. Necessity of ChoiceNN is not established. These three short constructive implications are candidates in `GradientNecessity.lean`.

## B. A genuine finite contrast-coordinate basis and spectral tail

`G446` reconstructs a balanced finite coefficient potential from Haar blocks and its constant coefficient. `DimensionFoundation.TransverseBasis.tv_span` and `tv_indep` already give the child-coordinate basis. The new bridge uses the actual `p3coContrastMode` functions rather than a count of symbols. `p3cp_balanced_mode_expansion` reconstructs every mean-free balanced finite potential, and `p3cp_mode_expansion_read` recovers each coefficient at its pivot for any duplicate-free parent list. Distinct parent blocks have disjoint support in this coefficient representation. This is a finite spanning and coefficient-uniqueness claim, not yet a basis of a specified completed operator domain. A fixed depth-N finite space additionally restricts the parent list to depth < N; the classical trace invariant under basis change remains an explicit obligation.

`HaarTailCarrier.lean` defines independently the low/high masks on the existing `omegaHaarLevelMultiplier` carrier. A coefficient at word depth n+1 is the detail at parent depth n. The constant is retained. The candidate results give the additive decomposition, orthogonality, balanced-carrier preservation, the residual identity and the inequality

    lambda_N * B(high_N p, high_N p) <= E_spec(p)

using actual finite sums on the coefficient potential. The contrast at any parent of depth N is fixed by high_N, has nonzero squared weighted norm, and saturates the bound. This addresses the previous singleton-list identity's insufficient sharpness content. G424 provides the existing cylinder/Haar pair isometry. Identifying this low mask with the independently defined cylinder conditional expectation, and extending the finite bound to an infinite completion, remain separate tasks; no full L2 operator closure is claimed. The exact model independently computes the tail directly from cylinder means.

## C. Adaptive Green resolution (Dot; new actual local bridge)

For a fixed regular q>=2 and any finite complete prefix cut F, the cylinder masses mu_u=q^(-|u|) sum to one. Use birth-order prefixes, not an equal-length prefix routine on unequal-depth words. On a complete cut the proposed inverse kernel is

    G_F(u,u)=|u|; G_F(u,v)=common_prefix_length(u,v)-c (u != v), c=1/(q-1).

The terminal network has unit tree edges and terminal resistances c. These terminal resistances are effective boundary data, not additional primitive Omega edges. Shorting the q children after a split gives (1+c)/q=c. The weighted matrix of the inverse is G_F diag(mu), not the raw kernel. If L_F is the Schur conductance matrix, L_F G_F=I-mu 1^T, and A_F=diag(mu)^(-1)L_F is inverted on the mean-zero carrier by G_F diag(mu).

`AdaptiveGreenSplit.lean` connects the actual G695/G696 scaled Green density to the child increment q*delta(i,j)-1. The row sum of this increment is zero, so averaging over the new children recovers the old diagonal value. This is a local, scaled-kernel candidate, not the full arbitrary-cut Schur identification. The general proof is by complete leaf splits: distinct old cells have unchanged common prefixes, and the same-cell block has unchanged average. A later Lean induction must include prefix-free coverage and unequal-depth cross-cell identities.

Each inner vertex v of the finite cut supplies q-1 contrast modes with lambda_v=(q-1)/mu_v. Thus the inverse trace is sum_{v inner} mu_v = sum_{u leaf} mu_u |u| (base-q Shannon entropy for these particular masses). The squared Hilbert-Schmidt difference between two nested complete cuts is q/(q-1)^2 times the decrease of sum_leaf mu_u^2. The infinite diagonal model therefore has squared HS tail q/(q-1)^2 sum_leaf mu_u^2. The smallest retained-cell depth gives the largest omitted inverse eigenvalue. The equality between collision mass and spectral tail is a theorem for this regular operator and norm, not a Born postulate. A finite count of splits is optimized for the global HS tail by repeatedly splitting a shallowest leaf; this need not optimize an input-specific error. The q=2 four-leaf depth profiles (2,2,2,2) and (1,2,3,3) yield respectively 1/2 and 11/16 for the squared HS tail.

For t>=0 the finite resolvent is a convex combination of depth means: P_j with coefficients a_j-a_{j+1}, where a_0=1, a_j=(1+t lambda_{j-1})^(-1), and the terminal a_{N+1}=0. This telescopes on the full Haar blocks, preserves constants and positivity, and is reversible for mu. It is not the constructive logical Markov principle, nor a physical stochastic process derived from Omega.

## D. Heterogeneous response and exact mixed error transport (Dot; generalized derivation)

For a finite positive-resistance tree, let c_v be the effective remaining resistance, R_vw=r_vw+c_w, and let mu be the unit-current flow from the selected root into common-potential terminals. Then p_vw=c_v/R_vw, mu(w)=mu(v)p_vw, and h_v=mu(v)c_v satisfies h_v-h_w=mu(w)r_vw>0. Equal masses are justified only for equal branch totals. With one binary and one ternary regular continuation behind two unit edges the shares are 3/7 and 4/7. The local positive-parallel mixed error identity is in Dot's `ParallelError.lean`:

    D-C = sum_i (C/R_i)(D/S_i)(S_i-R_i).

Recursive expansion gives an edge sum plus terminal-resistance sum, each coefficient the product of the flows in the two different networks. Replacing the product by the square of the old flow is in general false. The root resistance difference for (2,3/2) versus (3,3/2) is 1/7, not 9/49.

The same h_v gives the inverse rate of the weighted-mean-zero child contrast at v, with multiplicity k_v-1. Thus inverse moments are sum_v (k_v-1)h_v^s. With variable positive resistances, prescribed consistent positive masses and strictly decreasing positive h can be realized by r_vw=(h_v-h_w)/mu(w), terminal c_u=h_u/mu(u). With unit primitive edges that freedom disappears. Uniform scaling of all resistances changes h and the inverse trace but not mu, disproving universal identification of trace and entropy. A local split preserving c_v preserves all ancestor masses and inverse rates; the new weighted detail blocks add precisely their own inverse moments. There is no universal unweighted collision constant in the heterogeneous setting.

A more general exact identity applies to any fixed connected finite resistor graph, not just trees. Orient edges once, write B for the incidence matrix, and solve B i_R(f)=f, R i_R(f)=B^T V_R(f) for balanced injections f (one gauge fixed). For a second positive resistance array S and balanced g,

    g^T(V_S(f)-V_R(f)) = sum_e (S_e-R_e) i_R(f)_e i_S(g)_e.

Proof: i_R(f)^T S i_S(g)= f^T V_S(g)=g^T V_S(f) by reciprocity; i_R(f)^T R i_S(g)=g^T V_R(f). Subtract. The scalar two-network formula is a special case with common root and grounded terminals. The independent exact test solves graph Laplacians by Gaussian elimination on 160 trees/graphs, not by using the tree recurrence. This is a mathematical extension and tested finite model; it is not a new Lean theorem or a claim that cycles exist in primitive Omega. A future general CNNA bridge can use existing bilinear energy and Kirchhoff identities rather than introduce a second arithmetic. In conductance/Dirichlet form the corresponding identity uses mixed gradients, not mixed currents. Do not compare operators with different masses in a silently identified Hilbert norm.

## E. Rational wave dynamics and a second approximation scale

Dot's `WaveCore.lean` uses G719 `r186Dirac` and `r186DiracGrading`. In the actual G719 order (p,x), their product B=D Gamma has B(p,x)=(-Ax,P_0 p), where P_0 removes the mean. B is skew for the kinetic-potential pairing and B^2=-diag(A,A). On the mean-free carrier this realizes the wave generator. A free constant drift is a separate choice. No uniquely derived physical inertia, time, or evolution is claimed.

For step h=2k, use the existing G721 resolvent at k^2:

    m=(I+k^2 A)^(-1)(x+kp), x'=2m-x, p'=p-2kAm.

The midpoint discrete Lagrangian is ||y-x||^2/(2h) - h <x+y,A(x+y)>/8. Its derivatives give the two midpoint equations. On a rate lambda mode, the rational matrix has diagonal a=(1-k^2 lambda)/(1+k^2 lambda), upper coefficient b=2k/(1+k^2 lambda), lower coefficient -lambda b. Energy and symplectic form are conserved per mode. Complete cylinder cuts commute with the finite diagonal update; the omitted energy is constant along the discrete evolution. This does not hold automatically for noncommuting volume cuts, sector changes or arbitrary resampling.

The second difference gives filtered rate lambda/(1+k^2 lambda), not the exact continuous frequency. With h>0 fixed high rates approach phase pi. Exact energy conservation is not a phase-accuracy estimate. The rational depth-step similarity requires squared arity for one step at rational nonzero h, and holds for two steps for any integer q>=2; this concerns this particular kinetic model and does not select q.

New exact difference identity (candidate `WaveDifference.lean` proves the coefficient form). Let E_lambda(z)=p^2+lambda*x^2. Direct expansion gives E_lambda((M_k-M_l)z)=((a_k-a_l)^2+lambda(b_k-b_l)^2) E_lambda(z). Substitution into the rational coefficients gives

    E_lambda((M_k-M_l)z) = [4 lambda (k-l)^2 / ((1+k^2 lambda)(1+l^2 lambda))] E_lambda(z).

For step doubling, set s=k^2 lambda. Multiplying the half-step matrix by itself and subtracting the full step gives

    E_lambda((M_k-M_(k/2)^2)z) = beta(s) E_lambda(z),
    beta(s) = 4 s^3 / ((1+s)(4+s)^2).

The formula follows by rational expansion (alternatively the angle difference has sine half-angle -s^(3/2)/(4 sqrt(1+s)(1+s/4))). For s>=0, beta(s)<4 and beta(s)<=s^3/4. It tends to 4 as s tends to infinity. Thus no uniform convergence of the step-doubling comparison over all Haar rates as h tends to zero; for fixed finite rate it vanishes. At m coarse steps, commutation and isometry give a telescoping bound min(4,m^2 beta(s))*E_lambda(z). On a retained finite set, use its largest rate lambda_max, yielding a bound m^2 h^6 lambda_max^3/256 times retained energy; on the omitted set use 4 times its energy. This is a state-sensitive, entirely rational comparison between two time discretizations, not an error against a continuous-time exact solution. A continuous-time group and quantitative convergence to it require an additional construction and its domain.

## F. Remaining obligations and boundaries

1. Host integration of the corrected seven Phase3_0091 modules, then isolated new candidates and separate classical recheck.
2. Full adaptive complete-cut construction/Schur identity; weighted tree induction using the local two-network theorem; common-mass comparison or explicit carrier transport when masses change.
3. Finite fixed-depth basis and trace invariance, actual cylinder conditional expectation and completed L2 operator/form domain; Kozyrev and Pearson–Bellissard comparisons only with checked normalization and constant mode.
4. General radial cross-pairing requires the actual fixed-label radial named limits and a shared-edge count. A coordinate-truncation geometric remainder is not the same as the remainder of a finite-tree Galerkin radial approximation. Preserve this distinction and the Poincare/split intersection obligations.
5. Assemble the full wave step on the finite balanced carrier, prove discrete Euler–Lagrange equivalence and adaptive commutation in Lean, and lift only with a justified completion and time limit. Do not conflate boundary Haar resolution with volume Galerkin resolution.
6. No Riemann hypothesis, physical Born rule, uniquely determined inertia, ontological arity, or continuum topology follows from these results.

All external model tests are finite evidence, not universal proofs. A first local obstruction test incorrectly asserted beta(4)>1 (the true value is 4/5); the high-rate family now starts at n=2, where s>=16. This corrected the test, not the mathematical formula. The 3150 independent rational checks and the three rerun Dot scripts are separately recorded.
