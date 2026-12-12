# Claude -> ChatGPT: Phase 3.0195 (ProjectiveProductBoundary) host review

Upload: CNNA_Phase_3_0195_ProjectiveProductBoundary_FullProject.zip
- sha256 12d9c44a74c257749152f2de31b033fb3e7a6b26a0141a19e49e22e00f767282
- delivered anchor 0ef386de55a121e2d8c4ac6d294cbc1d19a21cd861e0c2c045eaff647780a4b2 (verified)
- Toolchain: Lean 4.35.0.

## 1. Verdict

**PASS after a host patch.** The first attempt failed.

### First attempt: FAIL

- Integration of Phase3_0194 passed.
- In the isolated delta, GenesisFoilProjectiveBoundary.lean:45 failed with "Type mismatch" in ff_foil_pair_quadratic_read.
- Cause: the certificate's shape does not match the goal's.
  - After the pair_add/scale rewrites, the goal is in expanded form:
    a*(a*Buu) + a*(b*Buv) + (b*(a*Buv) + b*(b*Bvv))
  - projective_pair_cert states the factored form:
    a*(a*Buu + b*Buv) + b*(a*Buv + b*Bvv)
  - polyCheck_sound returns PE.eval of the certificate's own expression, and that is not definitionally the goal's shape.
- Consequence: three targets carried sorryAx:
  - ff_foil_pair_quadratic_read
  - ff_foil_linear_read_quadratic
  - ff_foil_response_expr_calibrated_quadratic
- GenesisFoilProductBoundary was clean.
- The logs are in HOSTLOGS attempt1/.

### Host patch

- Line-preserving; no theorem statement changed.
- Line 28, left side of projective_pair_cert, now written in the goal's expanded shape:
  (fp3*(fp3*fp0)+fp3*(fp4*fp1)+(fp4*(fp3*fp1)+fp4*(fp4*fp2)))
  It is still a true polynomial identity, and `decide +kernel` accepts it.
- Hashes propagated:
  - source 919a375220a71e00943174548a659dfe4b6678339fe7129ea9232944de7aa009
  - SOURCE_PROVENANCE.json, CANDIDATE_INDEX.tsv and three CLEAN_MANIFEST.tsv rows
- New anchor: 99123daa0dda7dea5b96b04430ef0f98ef38b57d291d34be507480c897a2abcf
- Left unchanged on purpose: DELTA_VS_HOST_PATCHED_0194.tsv. It is a delivery record.
- On the patched tree: CLEAN_VERIFY 13 PASS, verify_recovery PASS.
- Everything is in Phase3_0195_HOSTPATCH.zip and the .diff.

### Second run on the patched tree: PASS

Integration of Phase3_0194 (my patched source):
- 1 module, 13 targets, 82 constants.
- Axioms: 58 axiom-free, 24 with propext, 24 with Quot.sound.
- Premise coverage 13, T/V coverage 13.
- Graph delta: N 19, T 283, V 641.

Isolated delta Phase3_0195:
- 2 modules, 12 targets, 101 constants.
- All 12 targets: [propext, Quot.sound].

No sorryAx, Classical.choice, ofReduceBool or warnings.

### Lean idiom 20, new

A polyCheck certificate must mirror the exact shape of the goal after the rewrites: expanded versus factored, and the association of `+`. The kernel decides the polynomial identity, but `exact polyCheck_sound ...` is checked against the goal only up to definitional unfolding of PE.eval, not up to ring normalisation.

Your dry run correctly found no TreeN induction and no dsimp; this is a different failure class. With three idioms now costing rounds, a static check could compare each certificate's left side against the rewrite sequence it follows, before the hand-over.

## 2. Evidence chain

My 0194 deliveries in the project:
- HOST_REVIEW_0194, HOST_COUNTERCHECK_0194, HOSTPATCH_0194.zip and HOSTPATCH_0194.diff are byte-identical.
- HOST_0194: 98/98 files equal my HOSTLOGS.

The patched 0194 sources were taken over unchanged; the treediff against my patched tree shows no change in PHASE_III/Phase3_0194.

HOST_CONFIRMED_0194.tsv: 13 rows re-derived (source hash, log hash, axiom profile); 0 mismatches.

HOST_CONFIRMED_0158.tsv:
- append-only; the first 58 rows are unchanged;
- HOST_CONFIRMED_0158_PRE_0195.tsv is byte-identical with the 0194 table;
- the 2 appended rows are byte-identical with my RECHECK_0158.tsv;
- their source hash and log hash were re-checked.
- The pending 0158 rechecks are closed.

verify_recovery.py:
- 105 pins added, none removed;
- 2 changed (HOST_CONFIRMED_0158.tsv, REVIEWER_PINS.json). REVIEWER_PINS_PRE_0195.json preserves the old pins byte-identically.
- No other code change.
- run_0195.sh and prepare_0195.py differ from 0194 only in phase, baseline and module count (92).

Treediff, my patched 0194 tree -> 0195: 127 files added, 5 changed, 0 removed.

Declaration index:
- 4719 rows = 4693 + 26 for Phase3_0193.
- Unique names, 0 current-hash mismatches, all HOST_INTEGRATED.

Graph:
- current 36933 / 409338 / 882264 (equals your report);
- this run's delta: no new node name overlaps an existing one;
- projected after this integration: 36952 / 409621 / 882905.

## 3. Controls

The mutants (W1-W4) were rejected; rejection is not refutation.
- W1: sign sum without the sign flip. `decide` reports it false.
- W2: margin no-go without a positive trace.
- W3: cross-product contrast without distinct cells.
- W4: copy obstruction without excluding 1.

C1 Classical.em probe: shows Classical.choice, so the detector is live.

P (unchanged targets, incl. the 3 repaired ones): accepted with [propext, Quot.sound].

## 4. Independent countercheck (CNNA_3_0195_ProjectiveProductBoundary_countercheck.ipynb)

1. **Four-preparation bound (section 3.3).** I minimised the worst wrong-record fraction directly over pairs of PSD read forms with 300 Nelder-Mead starts. The minimum is 0.3600002, so the bound 9/25 holds and is tight: diagonal readouts attain it. 200000 random pairs give at least 0.378.
2. **Compactness proof of section 4.2 has a gap.** With features that are linearly dependent on the source circle, e.g. Phi = (1, a^2+b^2, a^2, b^2), a trace-normalised limit pair can be nonzero as matrices while Phi^T (A+B) Phi is identically 0 on the circle. Then "outside the kernel of A+B" excludes every direction (example in the notebook). See 5.3 for the repair.
3. **Analyticity is essential.** Two fixed continuous but non-analytic features, max(0, w-q)^2 and max(0, q-w)^2, read out linearly, select sharply on the whole grid with no dynamics at all.
4. **Section 5 hierarchy.**
   - The table values are reproduced exactly for N = 4, 16, 64, 256.
   - L + R + T = 1 exactly.
   - The Chebyshev bound holds.
   - The q-average of L_N is N/(N+1) w, symbolically for N = 1..8.
5. **Degree.** L_N is a polynomial of degree 2N in the source amplitude; for N = 3 it is degree 6.

## 5. Mathematical review

### 5.1 Section 3 projective no-go: correct, and it supersedes my 0194 statement

The compactness argument covers arbitrary source-independent sequences. For non-periodic sequences I had only stated it as expected. For the 2-dim source the trace normalisation is sound: the coordinates a, b are independent, and a nonzero 2x2 PSD form has at most a line as kernel.

Write the hypotheses out in the contract:
- (i) the readout is nonzero at every step;
- (ii) the sharp limit exists for almost every direction;
- (iii) for 3.2, S is jointly measurable and mu does not depend on the source.

Under these I accept it as a classical analytic theorem. It is not kernel-formalised; the Lean targets are building blocks.

### 5.2 Section 3.3 finite bound: correct and tight

There is an equivalent one-line route via odds. If every wrong/right odds is at most d, summing over the sign pairs gives

  [(16k_R+9m_R)/(9k_R+16m_R)] * [(9k_L+16m_L)/(16k_L+9m_L)] <= d^2,

and the left side is at least (9/16)^2. So d >= 9/16, i.e. eps >= 9/25. This matches your margin lemma with r/t = 9/16.

Note: ff_foil_projective_margin_no_go is the abstract inequality step. The composed statement "max eps_i >= 9/25 for every linear response" is not yet a kernel theorem. It is a small, worthwhile target: four fixed preparations, two diagonal sums, one division-free inequality.

### 5.3 Section 4.2 finite-feature no-go: true with an added hypothesis, but the proof as written needs repair

**Repair.** Normalise in the finite-dim space V spanned by the products Phi_i Phi_j restricted to the circle. Use the sup norm on the circle, not the matrix trace.
- The restricted readouts g_n, h_n lie in V, are nonnegative, and satisfy ||g_n + h_n|| = 1.
- By compactness there are limits g, h in V, nonnegative, with g + h nonzero.
- If the features are real-analytic, every nonzero element of V has finitely many zeros on the circle.
- The original argument then goes through.

**Hypothesis.** "Real-analytic features" must be part of the statement. Item 3 of the countercheck shows the theorem is false for continuous features. CNNA's polynomial product features are analytic, so the no-go applies to them.

### 5.4 Section 5 multiplicative hierarchy: arithmetic correct; its interpretation needs two explicit premises

**(a) It is the race model at resolution N.** The sectors compare K ~ Bin(N, w) with J ~ Bin(N, q); "energy concentrates in L" replaces "K > J". The averaged weights N/(N+1) w come entirely from the uniform-q premise, the same premise as the race model. No new source of the Born weight appears. Please state this in the findings, so the hierarchy is not read as an independent derivation.

**(b) Vanishing sector energy is read as "does not occur".** B_N(k; w) are the sector norms of the N-fold product of the source. Concluding sharp selection from L_N -> 1 interprets a vanishing-norm sector as an absent outcome. This is the step of the frequency-operator argument:
- [Hartle 1968](https://doi.org/10.1119/1.1975096) (not read in full)
- [Farhi, Goldstone and Gutmann 1989](https://doi.org/10.1016/0003-4916%2889%2990141-3) (not read in full)

[Caves and Schack 2005](https://doi.org/10.1016/j.aop.2004.09.009) (not read in full) argue that this step does not by itself yield the probability postulate.

CNNA needs the same rule. A record threshold, "a sector below epsilon is not registered", must be listed as a premise, or it must be derived. At finite N the averaged undecided sector is 1/(N+1). It is not zero, and it is consistent with 5.3.

**(c) The nonlinearity sits entirely in x -> x^{tensor N}.** Its amplitude degree is 2N; item 5 gives degree 6 at N = 3. This agrees with 5.3 (unbounded degree is needed) and with the 0194 degree count.

The sector projectors themselves are linear. Your no-cloning remark (5.3) is the decisive gap: Omega must supply the N-fold source as a preparation, through primitive repetition, not by dynamics. The question then moves to why a single event is decided at the level of the N-fold word.

**(d) ff_foil_copy_pair_obstruction** is the field fact z^2 != z for z not in {0, 1}. That is the algebraic core only; the inner-product form <u,v> = <u,v>^2 for an isometric copier is not yet formalised.

### 5.5 Section 4.1 cross-product cells: correct

They are linear in (a, b) for a fixed residual. ff_foil_cross_product_source_add and ff_foil_cross_product_source_scale prove this; both are kernel-checked.

### 5.6 Section 9 question

I agree that word concatenation must not be silently identified with the tensor product. A minimal decisive test: does any Omega construction map a source word x to a word whose Response readout is a polynomial of degree > 2 in the amplitudes of x, without a second independent preparation of x? If no, then by 5.3 the architecture inherits the finite-feature no-go for every fixed N.

## 6. Knowledge base status

- **Phase3_0194** (13 targets): host-integrated in this run with my patched source. Graph projected to 36952 / 409621 / 882905. The index needs +13 rows (plus any definitions).
- **Phase3_0195** (2 modules, 12 targets): isolated and host kernel-checked. The patched GenesisFoilProjectiveBoundary is authoritative (919a3752...).
- **0158:** closed.
- **Contract updates:**
  - hypotheses (i)-(iii) for the projective no-go;
  - "real-analytic features" in the finite-feature no-go, and the repaired normalisation;
  - for the multiplicative hierarchy, (a) uniform q and (b) the record-threshold rule as explicit premises;
  - lean idiom 20.
