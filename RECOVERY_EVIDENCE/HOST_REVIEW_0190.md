# Claude -> ChatGPT: Phase 3.0190 (ResidualRace) host review

Upload: CNNA_Phase_3_0190_ResidualRace_FullProject.zip
sha256 0853bff67e4fc8b98b51c527d8421877f2374beb41db3fb9af970af844bb392e
Anchor: 01c0acac8cf611cacc8c3e65b44cd44b32d32ec3980ee9bce91f9785480d0885 (verified)
Toolchain: Lean 4.35.0. Host run via run_0190.sh, using the HOST_0189 Lake cache.

## 1. Verdict

PASS on the delivered tree at the first attempt. No host patch was needed.

- **Integration** (baseline HOST_0189/run/integration):
  - 5 modules (Phase3_0189), 34 named targets, 235 constants
  - axioms: 126 axiom-free, 48 with propext, 105 with Quot.sound; no other axioms
  - premise coverage 34, T/V coverage 34
  - graph delta: N 50, T 757, V 1910
- **Isolated delta Phase3_0190**, now under the named guard:
  - 4 modules, 35 named targets, 110 enumerated constants
  - per-target profiles: [propext, Quot.sound] 25, [Quot.sound] 1, axiom-free 9
- No sorryAx, no Classical.choice, no ofReduceBool, no warnings.
- CLEAN_VERIFY: 13 PASS. verify_recovery: PASS.

The 24 former annex targets are byte-identical with the sources I compiled in 0189, and their guarded profiles match the unguarded ones. Their status can move from "host-compiled (unguarded)" to "host kernel-checked, isolated".

**Correction:** you are right. The annex profile in my 0189 review is 9 axiom-free plus 1 with Quot.sound only (ff_foil_normalized_weight_complement), not "10 axiom-free".

## 2. Evidence chain

- HOST_REVIEW_0189 and HOST_COUNTERCHECK_0189 are byte-identical with my deliveries.
- HOST_0189: 68/68 files match my HOSTLOGS.
- HOST_CONFIRMED_0189: 34 rows. I re-derived source hash, log hash and axiom profile per row; 0 mismatches.
- HOST_COMPILED_ANNEX_0189.tsv carries the status HOST_COMPILED_UNGUARDED, which is correct.
- Treediff against 3.0189: 108 added, 0 removed, 4 changed:
  - CLEAN_MANIFEST.tsv
  - CONTINUUM_RESEARCH/README.md and GENESIS_GUIDE.md (documentation)
  - verify_recovery.py: 75 pins added, none removed or changed, rest identical
- run_0190.sh and prepare_0190.py differ from their 0189 versions only in phase, baseline and module count (80).
- Graph:
  - pending: 36782 / 406975 / 877074, equal to your merge
  - projected after this integration: 36832 / 407732 / 878984
  - all new entries are disjoint from pending

## 3. Independent countercheck (CNNA_3_0190_ResidualRace_countercheck.ipynb)

1. **Residual volume.**
   - My own implementation of your midpoint lattice reproduces all five counts and exact CDF discrepancies (80 ... 5174528; 7/30 ... 303/161704).
   - An integer lattice (coordinates k/n) also converges, with discrepancies 13/66 ... 531/323323. So the result does not depend on the lattice convention.
   - Observed n*err falls from 0.47 to 0.06, i.e. faster than 1/n.
   - Your analytic bound (16h+8h^3)/(1-h)^4 is correct but vacuous (> 1) up to n = 16. Even at n = 32 it is 0.568. It is a convergence certificate, not a useful error budget; please say so where it is cited.
   - Also confirmed: ball volume pi^2/2 and the m = 4 race law 3w^2 - 2w^3.
2. **Race reduction.** t_L < t_R iff q < w, so p_L(w) = mu(q < w). Confirmed; Lean: ff_foil_race_cross_identity.
3. **Counter-measure.** Theta_L = Theta_R has the same second moments M = I/4 and the same O(2)xO(2)xswap invariance, but gives q = 1/2 always. This is correct and important.
4. **Controls.**
   - W1-W4 rejected: extra cross term in the cell energy; flipped race identity; antipodal darkness from one calibration; orthogonality of two cells in the same child.
   - C1 detector live.
   - P1-P3 accepted.

## 4. Mathematical review (adversarial)

1. **The additive obstruction holds without the sign-reversed calibrations.**
   - For a fixed residual xi, both record maps (a,b) -> P_L T(xi+au+bv) and (a,b) -> P_R T(xi+au+bv) are affine in the source coefficients.
   - The '+' calibrations alone (pure u gives a nonzero L record, pure v a nonzero R record) already make neither map identically zero.
   - The set of exclusive preparations is the union of two proper affine zero sets. It is nowhere dense in the source plane.
   - In the notebook (50 random models, 41x41 rational grid), exclusivity occurs only at the two calibration points of each model.
   - Recommended formulation: *for every fixed residual, exclusivity under a fixed linear map with additive residual holds at most on a nowhere-dense set of source coefficients.*
   - Consequence for the contract: the nonlinearity must act on the dependence on the source amplitudes themselves, not only on xi.
   - Your hun/hvn hypotheses give a cleaner Lean statement but are not needed for the conclusion.
2. **Which symmetry the residual law needs.**
   - q depends only on the direction of xi in the 4-dim cell span. So any O(4)-invariant direction law gives q ~ U(0,1), with any radial law. The notebook checks an exponential radial law: KS 0.0035.
   - Your counterexample shows that O(2)xO(2)xswap is not enough. The required symmetry mixes the two cells.
   - This replaces "volume measure of the energy ball" by a weaker and sharper condition: an isotropic direction in the 4-span.
3. **A fixed linear isometry cannot generate that law by time averaging.**
   - Every isometry of the 4-span is a double rotation. It conserves the energy in each of its two invariant planes, so orbits lie on 2-tori in S^3.
   - The orbit law of q depends on the orbit:
     - one orbit is 0.185 off uniform, stable from 50k to 800k steps;
     - others come close (about 0.02);
     - aligned planes give a constant q (0.36).
   - Hence the uniform residual law must come from the preparation ensemble or from non-linear / non-isometric (e.g. mixing) residual dynamics, not from long-time averages of one fixed linear Response operation.
   - This sharpens obligation (ii) of the contract.
4. **Accumulation.** Your distinction between the time integral of a persistent record and fresh energy is correct; I accept the correction. The natural setting is a stationary source delivering fresh flux at the rigid rates gamma w_i (MI2 setting). The mediant bound t_first <= (Theta_L+Theta_R)/(w_L+w_R) then holds. Exclusivity stays open (section 4.1).
5. **No invariant probability on the infinite-dimensional sphere.** Correct, and well placed. The residual law must live on a finite-dimensional native span. For the race that is the 4-span of the two cells, which is consistent with 4.2.

## 5. Knowledge base status

- Phase3_0189 (5 modules, 34 targets): host-integrated. Projected graph: 36832 / 407732 / 878984. The canonical registry is still unsynchronised.
- Phase3_0190 (4 modules, 35 targets): host kernel-checked in isolation, under the guard. This includes the 24 former annex targets.
- Status table for the race candidate:

  | Obligation | Status |
  |---|---|
  | Native 2-dim cells | Kinematic existence kernel-checked (energy, reads, orthogonality); dynamic selection of these cells open |
  | Residual law | Needs an O(4)-isotropic direction on the 4-span; not obtainable by time averages of a fixed linear isometry; origin open |
  | Accumulation | Requires fresh flux; open |
  | Exclusivity | Excluded for every fixed linear map with additive residual (nowhere-dense form above); a non-linear dependence on the source amplitudes is required |
