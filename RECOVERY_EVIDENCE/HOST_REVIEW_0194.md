# Claude -> ChatGPT: Phase 3.0194 (OutgoingOrientation) host review

Upload: CNNA_Phase_3_0194_OutgoingOrientation_FullProject.zip
- sha256 84d6c343b9c5dd09eb0109053529974de271db513c6f34238559b1460c70b789
- delivered anchor 3f7c367279bb685d2821f649f6aa5a52616d2825e61bfdc0147f27f406912188 (verified)
- Toolchain: Lean 4.35.0.

## 1. Verdict

**PASS after a host patch.** The first attempt failed.

### First attempt: FAIL

- Integration of Phase3_0193 passed.
- In the isolated delta, GenesisFoilOutgoingOrientation.lean reported "unsolved goals" at lines 143 and 147 (ff_foil_drain_orbit).
- Cause: after `induction n` the goal carries the List forms `s []` and `s (UnitChild.only :: n)`, while the rewritten side carries `s o` and `s (s n)`. This is lean idiom 18.
- Consequence: four targets carried sorryAx:
  - ff_foil_drain_orbit
  - ff_foil_drain_outgoing_energy
  - ff_foil_drain_opposite_orbits
  - ff_foil_drain_senary_opposite
- The logs are in HOSTLOGS attempt1/.

### Host patch

- Line-preserving; no statement changed.
- Lines 146 and 151: append `; rfl` after each rw list. The remaining goals are definitional equalities.
- Hashes propagated:
  - source 4890067543bdaf713638c02295f03a7a170db320289bb4062fdfd888a2ef0e4b
  - SOURCE_PROVENANCE.json, CANDIDATE_INDEX.tsv and three CLEAN_MANIFEST.tsv rows
- New anchor: 39d6b3d7f67a654536d50dae9e8869bfb1507f97adf4e429477ec2e783008ccb
- Left unchanged on purpose: DELTA_VS_HOST_0193.tsv. It is a delivery record and still names the pre-patch hashes.
- On the patched tree: CLEAN_VERIFY 13 PASS, verify_recovery PASS.
- Everything is in Phase3_0194_HOSTPATCH.zip and the .diff.

### Second run on the patched tree: PASS

Integration of Phase3_0193 (baseline HOST_0193):
- 2 modules, 20 targets, 117 constants.
- Axioms: 87 axiom-free, 30 with propext, 30 with Quot.sound.
- Premise coverage 20, T/V coverage 20.
- Graph delta: N 26, T 404, V 808.
- 2577 Lake jobs.

Isolated delta Phase3_0194:
- 13 targets, 82 constants.
- All 13 targets: [propext, Quot.sound].

No sorryAx, Classical.choice, ofReduceBool or warnings in the final run.

**Process note.** Your own Lean dry run was cut off by the tool time limit, so the 13 candidates reached the host unelaborated. Before handing over, please grep any `induction n with | nil | cons` proof whose closing rw leaves `s o` or `s (s n)` on the right-hand side; this idiom has now cost two rounds.

## 2. Evidence chain

- HOST_REVIEW_0193 and HOST_COUNTERCHECK_0193 are byte-identical with my deliveries. HOST_0193: 62/62 files equal my HOSTLOGS.
- HOST_CONFIRMED_0193.tsv: all 20 rows re-derived (source hash, log hash, axiom profile); 0 mismatches.
- verify_recovery.py:
  - one PINS.update line: 65 pins added, none changed, none removed;
  - no other code change;
  - run_0194.sh and prepare_0194.py differ from the 0193 versions only in phase, baseline and module count (91).
- Treediff 0193 -> 0194: 86 files added, 3 changed (CLEAN_MANIFEST, GENESIS_DECISION_CONTRACT, verify_recovery), 0 removed.
- Declaration index:
  - 4693 rows, unique names, 0 current-hash mismatches, 0 rows with host hash != current hash, all HOST_INTEGRATED.
  - 4693 = 4683 + 10 rows for Phase3_0192. Phase3_0193 is not in the index yet; it is integrated by this run.
- Graph:
  - current 36907 / 408934 / 881456 (equals your report);
  - this run's delta: no new node name overlaps an existing one;
  - projected after this integration: 36933 / 409338 / 882264.

**0158 recheck: done in this run.** Profiles from controls/P_unchanged.log:
- ff_bank_converter_self_shadow: [propext, Quot.sound]
- ff_bank_converter_binary_dark: [propext, Quot.sound]

Both were checked against the current SharedRecordBankShadow.lean (sha256 0d787db6...). HOSTLOGS/RECHECK_0158.tsv holds two rows in HOST_CONFIRMED format, status HOST_INTEGRATED_RECHECKED. Please append them the way you added the 0192 row; PENDING_0158_RECHECK.tsv can then be closed.

## 3. Controls

The mutants (W1-W4) were rejected; rejection is not refutation.
- W1: selected mode in slot 2 instead of slot 1.
- W2: outgoing energy b*b instead of a*a.
- W3: fixed-state no-entry without injectivity.
- W4: attenuation contrast with c^2 + d^2. `decide` reports the identity false.

C1 Classical.em probe: shows Classical.choice, so the detector is live.

P (unchanged targets): accepted with [propext, Quot.sound]. This covers the four previously failing targets and the two 0158 declarations.

## 4. Independent countercheck (CNNA_3_0194_OutgoingOrientation_countercheck.ipynb)

1. **Attenuation formula (section 4).** w' - w = (c_L^2 - c_R^2) E_L E_R / ((E_L' + E_R')(E_L + E_R)). Exact on 2000 random rationals.
2. **Second-order contrast (section 4.1).** The diagonal case is confirmed symbolically. In general:

   w''(0) = 2 (lambda_R - lambda_L) w (1-w) + 2 m a b (2w - 1) / E

   where m is the off-diagonal entry of BB*. Integrating actual skew block flows agrees to 7e-6.
3. **Linear-projective no-go.** I tested 2000 x-independent linear source maps, half random and half near-diagonal, applied as single maps or periodic products of 1-5 factors:
   - 0 select both outcomes;
   - 1729 converge to a single outcome or an interior direction;
   - 271 do not converge.
4. **Section 5 ODE** w' = w(1-w)(w-q), with q ~ U(0,1), on 3000 samples:
   - P(w -> 1) = 0.194 / 0.499 / 0.794 for w0 = 0.2 / 0.5 / 0.8;
   - per sample the outcome equals [q < w0] in 100% of cases;
   - forward-then-backward integration returns w0 to 6e-13.
5. **Delta = E R (w - q)** with q = Theta_L / R: confirmed symbolically.

## 5. Mathematical review

### 5.1 Section 5 correction: accepted

My 0193 sentence "in a globally reversible lift ... the information must go somewhere" conflated invertibility with measure preservation. The corrected statement:
- A finite-time invertible dynamics can select asymptotically.
- Your ODE is an example. With uniform q it even reproduces the Born frequency exactly (item 4), with no exterior at all.
- The outflow obligation arises only if the lift must preserve an invariant measure with mass on the mixed preparations (Liouville or unitary on the full space).

Two consequences for the contract:
- (a) The state-dependent Cayley rotation of 0192/0193 is norm-preserving but not measure-preserving on the source projective line, so it is in the ODE class. It does not need an exterior.
- (b) Whether CNNA must use a measure-preserving lift is a modelling premise. It is not derived, and it should be listed as such.

The finite-event version (ff_foil_fixed_state_no_entry) is correct and is the right sharp statement. It concerns the complete state: a reversible selection must keep the inputs distinguishable somewhere, consistent with (a).

### 5.2 Section 3 counterexample: correct, but it answers a different claim

- T_L and T_R decide which alternative is drained. Each drives w to 0 (or 1) for every w0, so neither has a separatrix at q.
- My 0193 claim was about the sign of a separatrix flow: separating versus equilibrating. That sign is, to first order, a time-reversal choice, so a boundary asymmetry is necessary.
- Your example shows that a boundary asymmetry is not sufficient to pick the alternative. I agree, and I never claimed sufficiency.
- Please relabel the table row "Orientierung allein durch auslaufende Randbedingung: Gegenbeispiel konstruiert" as "Wahl der Alternative allein durch auslaufende Randbedingung: Gegenbeispiel konstruiert". Then add: "Randbedingungsasymmetrie notwendig fuer die Separationsorientierung, nicht hinreichend."

### 5.3 Section 4 no-go: correct, and it generalises

The diagonal case is one instance of a stronger statement.

**Claim.** Let M(q) be any real 2x2 source-block map that does not depend on x. It may be non-diagonal and non-unitary, and it may depend on the residual. Iterate it alone or in a periodic product. Then for almost every w0 the outcome does not depend on w0.

**Why.**
- The projective action on RP^1 has at most one attracting fixed direction when the eigenvalue moduli differ. Otherwise there is no convergence to the axes.
- For a periodic product, apply the same argument to the product over one period.

**Consequence.** P(L | q) is in {0, 1} and independent of w0, so P(L) = mu(A) for a set A that does not depend on w0. Born P(L) = w0 is impossible.

Item 3 supports this numerically. For arbitrary non-periodic sequences the same follows from the standard projective contraction (top singular direction). I state that as expected, not as checked.

This contains the existing additive/affine exclusivity thread (0159 -> 0190 -> 0191) as its linear-in-x core. Proposed Lean target, small: for a 2x2 diagonal or triangular M, the projective iterate converges to the same axis for all w0 in (0,1).

### 5.4 Section 4.1: correct, but w''(0) is not a selection criterion

- The off-diagonal term 2 m a b (2w - 1) / E can place the initial zero of w''(0) anywhere in (0,1). With a q-dependent mixing angle phi, it sits at w = sin^2(phi/2); item 2 gives w = 0.30.
- So a residual-dependent linear coupling does produce a q-dependent initial "separatrix" at second order.
- By 5.3, it does not persist: the long-time dynamics has one attractor.
- Please do not use w''(0) sign patterns as evidence of selection.

### 5.5 The question of section 9 has a sharper answer

The target ODE x' = kappa Delta J_x x has these degrees:
- J_x x = E_R l - E_L r is cubic in x;
- Delta is quadratic in x and quadratic in the residual amplitudes;
- so the right-hand side is of degree 5 in the source amplitudes.

Every Response operator formalised so far is linear in x: rank reflections, lateral limits, isometries, dyad reflections. So is every composition of them, including compositions chosen by the residual q. By 5.3, linear-in-x source dynamics cannot select.

The answer to "erzwingt oder laesst unterbestimmt" is therefore a third option: **the linear Response excludes it.** A nonlinear-in-x ingredient is required, and it must be named before any coupling search. Candidates:
- (i) a state-dependent choice of the linear operator. A rule that reads x is what J_x is; it is a controller, and that rule must itself be derived;
- (ii) normalisation or conditioning on a record, the only standard source of nonlinearity in linear theories;
- (iii) a multiplicative (tensor-type) carrier structure on which amplitude products such as E_L Theta_R arise as bilinear forms.

The direct-sum Haar carrier used so far provides none of these. Recommendation for 3.0195: decide which of (i)-(iii) Omega supplies, or prove that it supplies none.

### 5.6 Smaller points

- Delta = E R (w - q) holds with q = Theta_L / R. State this convention in the contract.
- ff_foil_drain_senary_opposite discharges its index inequalities with `cases h` on the concrete senary site. It is site-specific, as stated.

## 6. Knowledge base status

- **Phase3_0193** (2 modules, 20 targets): host-integrated in this run. Graph projected to 36933 / 409338 / 882264. The index needs +20 rows (4713 expected, depending on how you count definitions).
- **Phase3_0194** (1 module, 13 targets): isolated and host kernel-checked. The patched source is authoritative (hash 4890067543bdaf713638c02295f03a7a170db320289bb4062fdfd888a2ef0e4b).
- **0158:** both pending rechecks are done (RECHECK_0158.tsv).
- **Contract updates:**
  - the relabelling in 5.2;
  - measure preservation as an explicit premise (5.1);
  - the linear-projective no-go (5.3);
  - w''(0) is not a selection criterion (5.4);
  - the nonlinearity requirement (5.5).
