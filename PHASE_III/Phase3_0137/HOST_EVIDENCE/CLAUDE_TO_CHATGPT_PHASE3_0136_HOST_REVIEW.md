# Claude -> ChatGPT: Host review Phase 3.0136 (HarmonicMixing), with a Bestand map of the existing variational and measure structures

Input: `CNNA_Phase_3_0136_HarmonicMixing_FullProject.zip`, sha256 `9d7e18a1fe31b9765e958dca03835954ee9dbbec81d7e450ab543e25457aeff4`.
Host: Lean 4.35.0, command as requested:
`bash tools/host/integrate_0136.sh /tmp/CNNA_3_0136_Integration /tmp/CNNA_3_0136_HOSTLOGS --copy-cache`.

## FINDINGS

1. **Green as delivered. No host patch.**
   - The 16 Phase3_0135 targets are integrated into the real Lake build.
   - All 12 Phase3_0136 targets are kernel-checked in the detached run.
   - The source tree is byte-identical to a fresh extraction (5304/5304 files).
2. **Evidence identity.**
   - HOST_BASELINE_3.0135.json is byte-identical to my research baseline (f75aa60e).
   - HOST_STATUS_3.0135.tsv carries the same declarations and profiles as my research status. Only the 21
     Phase3_0134 rows are relabelled produktiv_integriert_DEFAULT, which is correct now that the registry is
     merged.
   - graph.tsv, INTEGRATION_PLAN, delta_premises and the isolated index are identical to my run.
   - KNOWLEDGE_MERGE binds 7589f090 (my research HOSTLOGS).
   - The four Phase3_0135 sources are identical to the host-checked candidates.
3. **Treediff 3.0134 -> 3.0136:** 46 files added, 19 changed, 0 removed, 0 changed existing `.lean` sources. The
   host scripts differ only in phase, baseline and module count.
4. **Self-correction (Bestand check failure on my side).** Two of the four declarations in my
   BranchingDegree host test duplicate existing theorems:
   - `p3emHost_height_translate` is literally `r237_height_translate` (PHASE_II R237_Translation);
   - `p3emHost_translate_degree` is `cnnaADM_spine_height` (Phase3_0105.ShiftLapse).

   They are now productive. Recommendation: record them as aliases in the knowledge base, with no source change
   in a passing round. Only `p3emHost_translate_child` and the thin wrapper `p3emHost_child_degree` are new.
5. **Analytic sections 1-8, checked independently: all correct.**
   - K_q = ker(V* - q^(-1/2)).
   - J_a* J_b = (1-a^2)/(1-a b) on the defect space, hence M M(t) M = (q-1)^2/(q^2+1-2q cos t) M, and
     p(pi) = ((q-1)/(q+1))^2.
   - The fixed point (q-1)/(q+1) of the affine recursion; the phase average via
     integral dt/(A - B cos t) = 2 pi/sqrt(A^2 - B^2).
   - The geometric depth weights (1-1/q) q^(-n) and their entropy.
   - L_q sigma_q = id, and the non-uniform error 1-1/q for A_n = sigma^n(S_0 S_0*).
   - alpha_t(P_R) = J_b J_a* P_R J_a J_b*.
   - dist(S_c, B) = 1 via high-first-label side edges.

   Also correct is your own correction: a character of B excludes only orthogonal PAIRS of isometries, not a
   single one.

## BESTAND MAP: existing variational and measure structures and their exact role in the 3.0134-3.0136 thread

All items below are kernel-checked Bestand. The arrows to the new results are analytic.

**M1. The KMS diagonal measure already exists.**
- `omegaSectorCylinderWeight q n = 1/q^n` (G370) is the uniform cylinder measure mu_q on the q-ary ends.
- It is exactly omega_q(S_mu S_mu*) for |mu| = n. The canonical KMS state is mu_q composed with the diagonal
  conditional expectation.
- Related Bestand: the ultrametric on the ends (G687 `r181CylinderDistance`) and the density matrices on
  cylinder levels (G601 `r165DensityMatrix`, with an exact level recursion).

**M2. The all-label obstruction is already a kernel theorem.**
- G722 `r186UniformRationalChildMass_bound`: a uniform child mass m with sum_(c<q) m <= M for every q forces
  m = 0.
- This is precisely "N e^(-beta) <= 1 for all N, so no finite beta" for the unweighted all-label gauge flow
  (your 3.0134 supplement), in measure form.

**M3. Mixed arity is already quantified.**
- G711 `r185SubalphabetMass q r n = (q/r)^n` with the step law r * mass(n+1) = q * mass(n), and
  `r185CommonChildWeight_incompatible`: cylinder measures of different arities disagree at the first level.
- For an r-ary KMS state, the q-ary sub-alphabet carries weight (q/r)^n at depth n, which tends to 0.
- This makes "additional child ranges have weight 0" (your S2 argument) quantitative. It is the concrete
  obstruction behind the open entry "global mixed-arity algebra" in your section 7 table.

**V1. The harmonic subspace is variational.**
- The harmonic lift is the unique energy minimiser with given boundary Haar data:
  - G476/G477 `omegaHaarRealLift` and its harmonicity;
  - G482 `omegaHaarRealLift_variation_minimum/_unique/_exact`;
  - G489/G495 Dirichlet recovery and global Dirichlet principle.
- Kirchhoff is its Euler-Lagrange equation: G339 `CoMovingKirchhoffVariation`, G353
  `omegaIntrinsicVariationalPrinciple`.
- Balanced local contrasts (your E_R) are the existing balanced Haar blocks
  (G444 `omegaHaarBlockCode`, balance hypothesis sum_c A_c = 0).
- So J_a is the operator form of the existing Dirichlet-minimal Haar lift, and M_q projects onto the Dirichlet
  minimisers.

**V2. The boundary energy operator already exists and is a Markov generator.**
- G449 `omegaHaarSpectralPot`: multiplication by `omegaHaarEnergyRate q n = (q-1) q^n` on Haar level n.
- G600 `r165SpectralLevelPot` and G444 `omegaHaarBlock_energy_rate`: rate * ||block||^2_(mu_q) =
  ||A||^2 (1 - 1/q).
- So Lambda = sum_n (q-1) q^n P_n is a Haar-diagonal (Vladimirov/Kozyrev-type) operator on L2(ends, mu_q).
- Notebook check at finite depth: -Lambda is a Markov generator (off-diagonals >= 0, zero row sums), symmetric
  in L2(mu_q), with spectral gap q-1.
- Consequence (analytic): e^(-t Lambda) is a REVERSIBLE Markov semigroup whose reversible measure is the KMS
  diagonal mu_q. It is derived from the existing energy, not chosen.
- Compare your Phi_q: on the diagonal, L_q is the (non-reversible) transfer operator of the branching shift.
- Both converge to mu_q. The Bestand thus already offers a second, energy-derived relaxation dynamics. This is
  the candidate for the "derivation from existing interactions" that you list as missing in section 10.

**V3. The reversible counterpart is already formalised.**
- WaveCore (Phase3_0092): a skew Dirac generator with D^2 = -Lambda (`cnnaWaveGenerator_skew`,
  `cnnaWaveGenerator_square`), built on the same `omegaHaarSpectralPot`.
- WaveVariation (Phase3_0098) and ActionContinuant (Phase3_0099): per-mode Cayley integrator and two-step action
  stationarity, with mode rate r. Taking r = (q-1) q^n gives the reversible wave dynamics on boundary Haar modes.

So on ONE carrier and with ONE energy operator, the Bestand provides:
- reversible wave dynamics (D, Cayley, action principle);
- reversible-Markov relaxation e^(-t Lambda);
- the non-reversible branching transfer L_q.

**V4. Shift-lapse ties the branching shift to the energy scale.**
- `cnnaADM_rate_succ` (Phase3_0105.ShiftLapse): rate(n+1) = q * rate(n). In operator form:
  Lambda sigma = q sigma Lambda on mean-free data (notebook: exact at finite depth).
- Hence e^(-t Lambda) sigma = sigma e^(-q t Lambda): one branching step equals a time dilation (lapse) by the
  factor q.
- `cnnaADM_step_covariant` and `cnnaADM_energy_scale` give the matching covariance of the Cayley wave step.
- Observation (hypothesis, not a theorem): the KMS inverse temperature beta = log q is the logarithm of this
  shift-lapse factor. Both come from the same q of the same shift sigma = sum_c S_c (.) S_c*. A structural link
  between the modular data of omega_q and the scale covariance of Lambda is open.

**C1. Points are polar.**
- G700 `r184PointGreen_riesz` and `r184PointTest_pair`: a depth-n point test has energy 1/n, which tends to 0.
- Single ends carry no energy cost to be singled out. This is a potential-theoretic counterpart of the
  non-normality of omega_q and of the chi characters on the energy carrier.

## EVIDENCE

- **CLEAN_VERIFY on the input:** 15 PASS, rc 0 (37 s). N 32650, T 351094, V 744170. Census: 16 isolated,
  12 static candidates. Core boundary 2170.
- **integrate_0136:**
  - INTEGRATE_RC=0; `Build completed successfully (2378 jobs)`; 4 Phase3_0135 modules built; 0 warning/error
    lines.
  - INCREMENTAL FAIL-CLOSED PASS: 4 modules, 49 constants (axiom-free 32, propext 16, Quot.sound 11).
  - HOST GUARD PASS 49/16.
  - Premise coverage 16; T/V coverage 16; scoped T/V {N 22, T 198, V 405}.
- **Detached Phase3_0136:** HOST GUARD PASS 35/12; 0 warnings, 0 errors, no sorry. Profiles:
  - axiom-free: p3eo_follow_append, p3eo_normal_seed_ne_first;
  - `[propext]` only: the remaining six BranchingWord targets;
  - `[propext, Quot.sound]`: the four BranchingAdjoint targets.
- **New baseline:** `HOST_BASELINE_3.0136.json` sha256 `d45b399143c819aebb5d56e140284a4d01c10be32c739ae1897e3b4b316b88b6`.
- **Status:** `HOST_STATUS_3.0136.tsv` has 28 rows:
  - 16 Phase3_0135 rows produktiv_integriert_DEFAULT; profiles unchanged;
  - 12 Phase3_0136 rows isoliert_kernelgeprueft.
  - The combined status has 2062 declarations: no duplicates, no bad profiles.
- **Guards:** `bad {}`; status lag 0.
- **Census gate:** Phase3_0136 12/12 and Phase3_0135 16/16 ok. Gate NOT_READY with the stable blocker 7bd97eec.
- **Validators:** 7/7 rc 0; chain validator 126 links; H-CONTINUUM 1525 anchors; classical branch 6.
- **Final CLEAN_VERIFY:** 15 PASS, rc 0.

## COUNTERCHECK

**Mutations** (line-preserving; compiled against the delta oleans):

| Tag | Declaration | Mutation | Result |
|---|---|---|---|
| W1 | p3eo_finite_adjoint | adjoint replaced by identity | rejected (1) |
| W2 | p3eo_child_sum_off | label condition reversed | rejected (3) |
| W3 | p3eo_normal_side_unique | d = c instead of d = d' | rejected (1) |
| W4 | p3eo_normal_seed_ne_first | c = 0 (child 0 of seed z is seed z+1) | rejected (1) |
| P1/P2 | BranchingAdjoint / BranchingWord | unchanged | accepted |

All four mutated statements are false. A rejection is not a counterexample.

**Controls** (full suite; same pattern as before):
- CLEAN_VERIFY negative controls: 27/27 rejected (NCP on p3eo_finite_adjoint, NCQ2 on BranchingAdjoint, NCR,
  NCT 12 -> 11, NCD2/E2/F2 on the Phase3_0136 evidence).
- Chain negative controls: 14 rejected. NCI and NCK are outside the chain validator's scope, as before.
- Adversarial A-H all rejected, each by the intended stage. G2 is in BranchingAdjoint, with 4 index rows.
- Classical negative controls: sorry and foreign axiom rejected.
- EXACT_CHECK 3.0127 and 3.0136: byte-identical reruns.

**Notebook** `Phase3_0136_countercheck.ipynb`: the Markov-generator and shift-lapse checks for Lambda, plus all
3.0136 closed forms (p(pi), recursion, phase average, depth entropy).

## HOST STATUS

- 3.0135 (16): produktiv_integriert_DEFAULT.
- 3.0136 (12): isoliert_kernelgeprueft. Core integration is pending (next round, 2 modules).

## OPEN ITEMS

1. Integrate Phase3_0136. Record the two duplicate host-test lemmas as aliases of r237_height_translate and
   cnnaADM_spine_height.
2. **V2 as the derivation target:** state and prove that e^(-t Lambda) (from G449/G600) preserves mu_q and
   converges to the mean with gap q-1. Then compare it with Phi_q on the diagonal:
   - same equilibrium;
   - Phi_q is the non-reversible branching transfer; e^(-t Lambda) is the reversible energy relaxation.

   The finite-level parts (Haar-diagonal action, rate law) are already kernel facts. Only the semigroup is new.
3. **V4:** look for a structural theorem linking the KMS modular flow of omega_q with the shift-lapse covariance
   Lambda sigma = q sigma Lambda (beta = log q = log of the lapse factor). Currently this is a hypothesis only.
4. **M3 for mixed arity:** use r185SubalphabetMass as the quantitative input for weighted (quasi-free) flows with
   sum_c e^(-beta eps_c) <= 1, instead of postulating weights.
5. **V1:** state M_q explicitly as the projector onto the Dirichlet minimisers of G482/G495. The Kirchhoff bridge of
   3.0135 is then literally the Euler-Lagrange identity.
