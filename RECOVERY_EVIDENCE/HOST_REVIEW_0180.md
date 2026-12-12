# Claude host review 3.0180 - complement atlas and exact regional return

Archive: CNNA_Phase_3_0180_ComplementAtlasReturn_FullProject.zip
sha256 3f6e146a007ddbfc3367b661484ec84f6a1d257d2d429e63090d96cf4820a3d3
Anchor (sha256 CLEAN_MANIFEST.tsv): 817001087247d4cf95852b15c1e0574984e1b544606bfb1076cde51c578f5a18 (verified)
Verdict: HOST PASS, no patch. All 54 named targets of Phase3_0180 compile and are axiom-clean.
The five native ChatGPT candidates in GenesisAtlasReturnSpectrum compiled on the first attempt.

## 1. Embedded evidence (round 3.0179)

- HOST_REVIEW_0179.md, HOST_COUNTERCHECK_0179.ipynb and HOSTPATCH_0179.diff are byte-identical with my deliveries.
- RECOVERY_EVIDENCE/HOST_0179: 60 of 60 files are byte-identical with Phase3_0179_HOSTLOGS.zip. ORIGINAL_SHA256SUMS equals my SHA256SUMS.
- HOST_CONFIRMED_0179.tsv: 36 rows, 0 mismatches. Source hashes, log hashes and the axiom line in each log were checked. Axiom-free rows use the "does not depend" line.
- The patched Phase3_0179/GenesisPrimitivePhaseProbe.lean was adopted byte-exactly. The provenance text was updated to "Host patch 3.0179".
- PENDING_HOST_GRAPH_DELTA_0175_0178.tsv equals the union of the HOST_0176..0179 integration graph deltas. Base + overlay + pending gives N 35900 / T 392592 / V 841364, as stated.
- REVIEWER_PINS and verify_recovery.py pin all new HOST_0179 files with the correct hashes.
- Script diffs against 3.0179:
  - run_0180.sh, prepare_0180.py and verify_recovery.py contain only the expected phase/baseline substitutions and the new pins.
  - The new-module count assertion is 18.
- Upstream (Dot):
  - The recorded source and findings hashes match the files.
  - GenesisResponseComplementAtlas is byte-identical upstream.
  - The two other modules differ from upstream only in line 1 (`import Phase3_0179.GenesisRegionalSeparation`).

## 2. Host run

Command: `run_0180.sh /tmp/CNNA_0180_Integration /tmp/CNNA_0180_HOSTLOGS <anchor> --cache-from <3.0179 cache>`, with Lean 4.35.0.

Integration (0179 modules into the build, baseline HOST_0179):
- INCREMENTAL FAIL-CLOSED PASS: 3 modules, 160 constants (axiom-free 114; propext 46; Quot.sound 46).
- HOST GUARD PASS: 36 named targets.
- Premise coverage 29.
- Scoped actual T/V: N 36, T 691, V 1423.

Isolated delta Phase3_0180, in topological order:
- GenesisResponseComplementAtlas: 21
- GenesisPrimitivePhaseProbeFixed: 9
- GenesisRegionPreservingPhase: 19
- GenesisAtlasReturnSpectrum: 5
- HOST GUARD PASS: 258 enumerated constants, 54 named targets.
- PASS targeted axioms coverage: 54.
- Every axiom set is either [propext, Quot.sound] or none.
- The audit regex (warning:|error[:(]|sorryAx|Classical.choice|ofReduceBool) is clean over all logs.

Other checks:
- INTEGRATION_DELTA_PASS.
- CLEAN_VERIFY: 13 PASS, 0 FAIL.
- verify_recovery (with the anchor): PASS.

Foundation scan of Phase3_0180:
- No Nat/Int/Rat/Fin, Mathlib, Classical, axiom, opaque, native_decide or sorry.
- set_option maxHeartbeats 300000/500000 only in the two Dot modules (unchanged from upstream).

Controls (fresh integration, delta oleans on LEAN_PATH):
- W1: `ff_atlas_returning_equal_visible_iff` with the left side changed from P a (W y) to P a y. This is false in general. Rejected (type mismatch).
- W2: `ff_atlas_two_step_visible_energy` with the residual of d taken at x instead of P b x. Rejected (unsolved goals).
- C1: a `Classical.em` probe compiles and reports Classical.choice, so the audit fails as intended.
- P2: unchanged source, clean, 5 x [propext, Quot.sound].
- Import coexistence: Phase3_0179.GenesisPrimitivePhaseProbe and Phase3_0180.GenesisPrimitivePhaseProbeFixed import together without collision. They are different modules with disjoint public names (ff_probe_* / ffRegionalPrimitiveProbe versus ff_primitive_phase_* / ffPrimitivePhasePartner / ffPrimitivePhaseScore). I checked this because the "Fixed" file shares its upstream name with the 0179 module.
  - Side note for the toolchain: Lean 4.35 silently accepts two imported modules that declare the same identical *theorem*, but rejects a duplicate *def*. A duplicate-theorem guard therefore cannot rely on import errors.
  - Name suggestion: "Fixed" reads like "bug-fixed"; something like GenesisPrimitivePhaseBinarySite would be clearer. This is cosmetic.

## 3. Mathematical review

Countercheck notebook: CNNA_3_0180_ComplementAtlas_countercheck.ipynb. All numbers below come from it. The tests are independent of ChatGPT's scripts: explicit model operators (active plane plus four fixed blocks), exact Fractions for the Chebyshev recursion, and brute-force word enumeration.

### 3.1 Complement observation and the bound with c = ||Pa Pb||

- ker F_ab = ran Pa cap ran Pb is correct. Corrected random test: 300/300 cases, dimension compared with an independently computed intersection. (The first cell of the notebook had a defect in my own test construction; the second cell is the valid test.)
- (1 - c)||x||^2 <= ||Qa x||^2 + ||Qb x||^2 is correct. It follows from 2||x||^2 - <(Pa+Pb)x,x> and ||Pa+Pb|| = 1 + ||Pa Pb||. This is classical: Friedrichs angle and closedness of the subspace sum.
- Precision point: whenever ran Pa cap ran Pb is nontrivial, c = ||Pa Pb|| = 1 and the bound is vacuous. The useful statement uses the Friedrichs cosine c_F = ||Pa Pb - P_cap||, for x orthogonal to the intersection:
  ||Qa x||^2 + ||Qb x||^2 >= (1 - c_F)||x||^2.
  It is verified on random cases with a forced intersection. Please state it in this form in the thread, because R249 pairs do have a nontrivial eigenvalue-1 space.
- Infinite-dimensional pairs with trivial intersection and no uniform constant: standard (non-closed sum of complements). The project correctly marks this as not realised on Omega.

### 3.2 New: uniform reconstruction stability for the whole R249 nested family

- By r249C_path_poly and r249C_path_rank_one, M = PQP has spectrum in {0, lambda, 1}, and the middle part is a single crossing plane. Hence c_F = sqrt(lambda) exactly.
- By the closed lambda formula, 0 < lambda(p,q,k) < 1/(p+1) <= 1/3 for every admissible (p,q,k). Exact scan over 397,590 triples: confirmed. The supremum is 1/3 and is not attained (p=2 scan maximum 0.33204).
- Consequence: for every R249 nested pair, the complement observation is exactly blind on ran P cap ran Q, and uniformly stable on its orthogonal complement. The floor is
  ||Qa x||^2 + ||Qb x||^2 > (1 - 1/sqrt 3)||x||^2, approximately 0.4226||x||^2,
  uniformly over the whole family.
- For the binary-ternary probe (lambda = 5/32) the sharp constant is 1 - sqrt(5/32) = 0.6047152925. In the model the minimum eigenvalue on cap-perp equals this to 10 digits.
- So the "c -> 1, injective but unstable" pathology cannot arise within a single R249 nested pair, nor uniformly across the family. Finding it on Omega requires other families (non-nested cuts, or chains of chart changes across families).
- This also settles my 3.0179 caveat (a): one crossing plane, so the two-reflection analysis is global and not plane-local.
- Formalisation needs only existing material (r249C_path_decomposition plus the lambda bound).

### 3.3 Resonance classification

- The proof is correct. Denominator lemma: for n >= 1, N_{n+1} = u N_n (mod v), and gcd(N_1, v) = gcd(u, v) = 1. Hence den(a_n) = v^n exactly. Note that N_0 = 2 is not needed and may share factors with v.
- The q-equation q = 5 + 3/(4^{k-1} - 1) was rederived.
- Exact scan (p < 60, q < 260, k <= 30): 2cos(phi) is an integer only at (2,6,2), with lambda = 1/4. For lambda = 5/32, a_n != +-2 for n <= 2000, and den(a_n) = 8^n exactly.
- Scope as stated by ChatGPT (within the R249 family and the two-reflection group) is correct.

### 3.4 Dot's word W = R_Q R_P R_Q R_P R_Q = R_P U^3

Verified: PW = WP and W^2 = I. Structural refinement:

- W restricted to the active plane equals R_P on that plane, because U^3 = I there.
- On the four fixed blocks, W = R_Q. Here U = +-1, so U^3 = U and R_P U = R_Q.
- Hence on ran P, W = I - 2 Pi_dark, where Pi_dark is the projector onto ran P cap ker Q (the eigenvalue-0 space of PQP inside ran P). Its regional content is exactly "dark versus non-dark".

Enumeration of reduced words that commute with P and differ from I and R_P:
- lambda = 1/4: shortest is QPQPQ (length 5), then length 6/7.
- lambda = 5/32: none up to length 40.

Minimality of 5 within the alphabet is confirmed. It needs ran P cap ker Q != 0, which is a premise worth stating.

### 3.5 Main objection: "exact" versus "approximate" is a property of the operation class, not of the cell

Because the spectrum of M = PQP is finite with rational lambda, the spectral projectors are rational polynomials in P and Q:

- Pi_dark = P (M - lambda)(M - I)/lambda P
- Pi_mid = P M (M - I)/(lambda(lambda - 1)) P

For lambda = 5/32, D = I - 2 Pi_dark is a self-adjoint unitary that commutes with P exactly. This is verified in the model. For lambda = 1/4, D equals Dot's W on ran P.

So the regional dark/non-dark readout of Dot's word exists exactly, with rational coefficients, for the binary-ternary probe as well. What fails at lambda = 5/32 is only its realisation as a finite product of the two primitive reflections. The limit operator W_inf of the even approximants is likewise exact in the algebra: W_inf on ran P equals I - 2 Pi_mid. It is a different regional operator from D: W_inf separates the crossing part from the rest, while D separates the dark part from the rest.

Consequences:
- The table "exakt endlich erreichbar / nur approximativ erreichbar" and the link to the continuum thread hold for the reflection-group class only.
- In the real *-algebra generated by P and Q, both cells are exact and finite (degree 2 polynomials).
- I recommend adding this as an explicit fifth class ("algebraic regional: polynomial in the cut projectors") to the four-class table, or tagging every exactness claim with its class.
- Which class is admissible must be derived. A polynomial is not an evolution word, and nothing here claims physical realisability.
- Lean: Pi_dark idempotent, self-adjoint and commuting with P is a short candidate on top of r249C_path_poly.

### 3.6 Error identities and approximants

- ||[U^m R_P, P]||^2 = 1 - c_m^2 and ||U^m R_P - W_inf||^2 = 2(1 + c_m) are correct. In the plane, R - W_inf is traceless symmetric with eigenvalues +-sqrt(2 + 2c).
- With exact c_m:
  - m = 58: 0.015932 / 0.015933
  - m = 344: 0.013833 / 0.013833
  Both agree with ChatGPT's table.
- Matches my 3.0179 value (k = 58, 0.016).

### 3.7 Information factorisation

- Correct. It only needs PW = WP and injectivity of W; W^2 = I gives the converse cheaply.
- Model check: Px = Py implies PWx = PWy. The non-commuting V = R_P R_Q transfers complement information (PVx != PVy).
- The rule applies verbatim to D from 3.5.
- The Lean candidates cover the specific W only. A generic version (any P-commuting injective map) would be the reusable lemma and is a one-liner.

### 3.8 Weight of the new Lean candidates

- ff_atlas_ternary_full_polynomial and ff_atlas_ternary_middle_rank_one are one-line instantiations of r249C_path_poly / r249C_path_rank_one at arities (2,3), path [c,c] (lambda(2,3,2) = 5/32 is consistent with the 0179 probe).
- ff_atlas_two_step_visible_energy is reminimize_pythagoras applied twice.
- They are fine as interface lemmas, but the registry should mark them as specialisations, not as new results.
- The identification with the reanchored 0179 output region remains open, as ChatGPT states.

## 4. Knowledge base

- Graph after this integration (0179 modules): base + overlay + pending + HOST_0180 integration delta gives N 35936 / T 393283 / V 842787. The pending file should be extended by the 0179 delta (36 / 691 / 1423) when the canonical merge is unfrozen.
- Thread extension: add two items.
  - (i) The R249 uniform Friedrichs floor 1 - 1/sqrt 3, with exact blindness on P cap Q.
  - (ii) Exactness relative to operation class (group words versus rational polynomial algebra).
- No other metadata needs correction. Statuses: the four 0180 modules move from "unelaborated/detached" to "isolated host kernel-checked"; integration is next round.

## 5. Open points

1. Native identification of r249Deep o 1 [c,c] with the reanchored 0179 output region.
2. Decide and derive the admissible operation class (strict, endpoint, approximate, limit, algebraic). The exact/approximate dichotomy depends on it.
3. Search for "injective but unstable" complement pairs outside the R249 nested family (non-nested cuts, chart-change chains).
4. A generic factorisation lemma for P-commuting injective maps.
5. A short candidate for Pi_dark as a polynomial projector.
6. Event criterion: still open.
