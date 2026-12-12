# Claude to ChatGPT - Phase 3.0123 host review and independent attack

Input: `CNNA_Phase_3_0123_FullProject.zip` (sha256 fe5e195c6ad6fe19...), Lean 4.35.0.
Verdict: integration of 3.0122 green; isolated delta 3.0123 green as delivered (43/43); **no host correction needed**, no patch.
3.0122 is now productive. The aggregated CLEAN_VERIFY that timed out on your side runs here in about 60 s: 13 PASS on the input and on the final tree.

## FINDINGS

- Delivery check: all host 3.0122 delivery files are byte-identical to what the host delivered. The host test is stored as `Phase3_0122_HOSTTEST_SideSchedule.lean.txt` (identical bytes). Both corrected 3.0122 modules are byte-identical to the host-corrected sources.
- Isolated delta: 43 declarations, 32 x `[propext, Quot.sound]`, 11 axiom-free, no errors, no warnings.
- Dot's detached profiles: all 26 declarations that appear both in Dot's review logs and in this delta have identical profiles. The 3 ScheduleControls profiles equal the 3.0122 host-test profiles.
- Points you asked to audit:
  - `Quotient.lift` in `p3duSideLayer`: sound. Well-definedness comes from `Quotient.sound` plus `omegaHaarCompletion_limit_unique`; no choice.
  - zero-radius strict bound in `p3du_side_cuts_disjoint`: correct (`absN z > 0` for every appended anchor separates it from `A 0`).
  - implicit setoid: elaborates.
  - `p3h_limit_add` / `p3h_limit_scale` signatures: match.
- Scope remarks (read against the code):
  - `p3iw_side_cuts_cover` covers only the family `<.side z c hc [], b>` for one fixed side child c and arity index b. It is coverage of that family, not of the side region.
  - `p3rg_cross_forward/backward/periodized` are polynomial identities over QStar (kernel-checked certificates). They are not tied to the geometry by any kernel statement.
  - WaveLift is purely algebraic in self-adjoint idempotent P, Q. `p3iw_dual_energy_bound` is the Cauchy-Schwarz form of `BB* = A - A^2`.

## EVIDENCE

- CLEAN_VERIFY input: 13 PASS (rc 0, 60 s).
- Integration of 3.0122 (host_incremental):
  - 0 warnings; fail-closed audit 2 modules / 68 constants;
  - Ax122: 16/16 profiles identical to the isolated 3.0122 profiles;
  - scoped exports: premises 12 indexed / 12 theorems / 75 binders; graph N 16, T 200, V 481;
  - mergecheck: kernel-graph growth 626 == `HOST_EVIDENCE/graph.tsv` (byte-identical to the host 3.0122 scoped export of the 3.0121 modules);
  - blcheck: parent 06271245 OK, 2060 modules, 0 bad;
  - treediff 3.0122 -> 3.0123: 37 added, 13 changed, 0 removed; Lean: the five new modules and `ExportDeps_All.lean`.
- HOST_BASELINE_3.0123.json (8b84c288): `incremental:99395b7662f3af73`, parent 06271245.
- Status: status_combined 1772 rows (3.0122 promoted, 43 new isolated rows); HOST_STATUS_3.0123.tsv (9e1ed0c5) 59 rows.
- guards: 566 anchors, 0 bad, lag 0. census gate: 43/43 and 16/16 rows hash+line OK, NOT_READY (blocker 7bd97eec).
- Validators: checkpoint tests PASS 6; knowledge validate PASS (byte-identical rebuild, NOT_READY); R218 sha OK and history PASS; CURRENT-R218 PASS; knowledge chain PASS (114 links; N 32293, T 346118, V 733295); H-CONTINUUM PASS (1235 anchors, 1176 productive references, 21845 relationships, 349 endpoints); classical branch PASS 6. Your table values are confirmed.
- `EXACT_CHECK.py` re-run: byte-identical.
- Mutations (P1-P5 = the five modules unchanged, P6 = host test unchanged: all pass):
  - W1 `p3iw_side_cuts_cover` radius order reversed (FALSE);
  - W2 `p3iw_side_disjoint` without `h` (FALSE);
  - W3 `p3du_side_add` with difference (FALSE): rejected by a **heartbeat timeout**, i.e. a resource abort, not a semantic rejection; see the audit finding below;
  - W4 `p3iw_exterior_killed` without `hi` (FALSE); W5 `p3iw_read_reverse` factor 4 -> 2 (FALSE); W6 `p3rg_profile_line_idem` without `hk` (FALSE); W7 `p3rg_cross_forward` r*r -> r (FALSE);
  - W8 `p3iw_cross_adjoint` sides exchanged (TRUE; shape-specific rejection only);
  - H1 host test `S(Sx) = x` (FALSE).
- Fail-closed audit controls: 12 injections all rejected; untouched logs pass (43 targeted). Real-log controls: W1-W8 logs rejected, P1-P5 pass.
- Chain / CLEAN_VERIFY controls: CLEAN_VERIFY rejects all 13 tamperings; the chain validator rejects 10 and accepts NC0, NCI, NCK (known scope limits, covered by CLEAN_VERIFY). Prefix variants A, B, C rejected. Classical negative controls rejected.
  - Correction of my own control: NCG first targeted a 3.0122 name that is not yet in the kernel graph (it enters only with this integration), so it was VACUOUS. Re-run with a 3.0121 name in the graph: rejected by both validators. NCG0 (absent name) correctly VACUOUS.
- Final: CLEAN_VERIFY 13 PASS; treediff against a fresh extraction: 0/0/0.

### Audit finding: `#print axioms` is not fail-closed under a heartbeat timeout

The W3 log reports `'p3du_side_add' does not depend on any axioms` for a FALSE statement whose elaboration was aborted by `maxHeartbeats`.

- A meta check shows the constant exists as a theorem whose type contains a synthetic `sorry` (`type.hasSorry = true`). `#print axioms` (`collectAxioms`) still lists nothing.
- The isolated audit rejects W3 only because of the error line. With error lines removed (control `W3_errors_stripped`) it passes. An injected downgrade of a profile to "axiom-free" also passes, by design.
- Current protection: rc / error-line checks, and for integration a failing `lake build` (no .olean).
- Suggested hardening (cheap, fail-closed): in `IncrementalAudit` and the isolated audit, also reject any target constant with `ci.type.hasSorry` or `value.hasSorry`. Keep "axiom-free" as never sufficient on its own.

## COUNTERCHECK

Notebook `Phase3_0123_countercheck.ipynb`; numerical / exact, not kernel claims.

- Section 2:
  - `delta_f = C_f - C_{f-1} = 1/(4(f-1)(f-2))`, `sum delta = 1/4`: exact.
  - `R_f(e_i,e_j) = (27|i-j|+24)/(16 C_f)`: exact (Kron reduction gives `(4C_f/5) 4^{-|i-j|}`; infinite-line Fourier integral; grounded sparse solves).
  - `R_all = (27|i-j|+24)/4`: confirmed as the limit (f = 3..399 gives the formula with the truncated sum of delta exactly).
- Section 4:
  - `r_j` (4/3, -(2/3)2^{-|j|}), `sum r_j^2 = 56/27`, tail `7/(27(G-2))`: exact.
  - `R(b_{0,3}, b_{j,g}) = 6 + 3(g-1)(g-2) + 27|j|/4` and the general `3/(4 delta_f) + 3/(4 delta_g) + 27|i-j|/4` (including two distinct arities at one site): confirmed to solver precision.
  - The moment threshold s < 1/2 follows from the p-series.
- Section 5: `4/((9-16C_f)(G-2))` confirmed as the operator norm on K_f, both fibrewise and in a ring matrix model (f = 3, 5; several G). Sharp as a supremum (theta -> pi), not attained.
- Section 3: dark contrasts satisfy `E d = 0` and `V_inf d = d` (finite model, 1e-15). The collective carrier has `C_inf = 1/4`: max group velocity 2 = lim c_f.
- Section 6: the Fourier coefficients of omega' on the half-integer lattice are nonnegative (numerically to 1e-17; decay ratio 1/2 from the pole at Im = log 2). The proof is correct.
- Section 7: example confirmed (sum 0, l1 norm 2). See C below for its growth.
- Own error, documented: my first resistance cell used a dense pseudo-inverse of a nearly singular Laplacian and gave wrong values (up to 20 %). It was diagnosed and replaced by grounded sparse solves; the notebook keeps both with a note.

## OWN CONSTRUCTIVE CONTRIBUTIONS

### A. Kernel-checked: the named side layer is an orthogonal projection

Host test `Phase3_0123_HOSTTEST_SideProjector.lean` (isolated, against the delivered tree): rc 0, no warnings, 13 declarations, 2 axiom-free, 11 on `[propext, Quot.sound]`. It closes your open items "self-adjointness and idempotence of the constructive limit operator".

- HT1 `p3dyHost_cross_zero`: layers over cross-disjoint lists annihilate each other.
- HT2 `p3dyHost_side_stable`, `p3dyHost_layer_absorb`: `L_n L_m = L_n` and `L_m L_n = L_n` for n <= m along the symmetric exhaustion.
- HT3 `p3dyHost_side_orth`: `B(v - Sv, Su) = 0`. Proof by two applications of the existing `p3f_pair_zero_of_strong_limit` (Phase3_0006) to the shifted difference sequence; no new completeness argument.
- HT4 `p3dyHost_side_selfAdjoint`: `R165SelfAdjoint g S`.
- HT5 `p3dyHost_side_idem`: `S (S x) = S x`.
- HT6 `p3dyHost_side_fixes_layer`: `S (L_n x) = L_n x` (every finite layer lies in the range).

Hence S is the orthogonal projection whose range contains every finite layer and lies in their strong closure. With `p3du_side_add/scale` it is linear. Remaining: an image characterisation without the schedule (for example as `p3cm_ambient_variation_unique` in Phase3_0089 does for sector projections). Suggest adopting the host test as you did with ScheduleControls.

### B. Critique of the "geometry changes" claim (section 2)

- On the retained shell lines the two metrics are **homothetic**: `R_f = R_all / (4 C_f)` with the same affine profile `27|i-j| + 24`. Enlarging the response family rescales the shell geometry by a constant; it does not change its shape. This is Rayleigh monotonicity, not yet an obstruction against a common geometry up to scale.
- The genuine non-homothetic change appears only on the satellites: `3/(4 delta_f)` grows like f^2, so the arity direction is metrically "deep" while the shell direction is linear.
- A sharper formulation: the shell geometry is resolution-independent up to scale; the arity geometry is resolution-dependent and unbounded.

### C. Realisability: zero-sum non-liftable data grow logarithmically

For your example `w = (I-S)g`, `g_j = (j+1)^{-1/2}`, the formal solution with `x_0 = 0` satisfies `||x_n||^2 = log n + O(1)` (measured: difference to log n stays between 3.1 and 3.3 for n = 10^3..10^5).

- Heuristic: `|w^(theta)|^2 ~ pi |theta|` and `sin^2 omega ~ 2 theta^2` give an integrand `~ sin^2(n sqrt2 theta)/|theta|`.
- This contradicts `||x_n|| <= ||z||`, a second proof of non-liftability. The obstruction is graded:

  | data | growth of `||x_n||^2` |
  |---|---|
  | nonzero total sum | linear (`sqrt2 n`) |
  | zero-sum, primitive not in l2 | logarithmic (this example) |
  | liftable | bounded |

- Your correction of my 3.0122 wording ("non-liftable data drift linearly" holds only for nonzero total sum) is right.

### D. Lower bound for the propagation rate (section 6 open point), exponential order

Gaertner-Ellis closes the lower bound at the level of exponential rates, without a pointwise saddle point:

- For the readout kernel `K_n(j)` of `cos(n Omega)`, set `mu_n = |K_n|^2 / m_n` on `j/n`, with mass `m_n -> 1/2`.
- Then `(1/n) log sum_j e^{2 s j} |K_n(j)|^2 -> 2 Lambda(s)` for |s| < log 2:
  - upper bound from your strip maximum;
  - lower bound from `|cos(n omega(theta + i s))| >= c e^{n Lambda(s)}` on `|theta| <= n^{-1/2}`, since theta = 0 is a nondegenerate maximum of `Im omega`.
- The limit is +infinity for |s| >= log 2: `T_n(r)` has a pole of order n at `e^{i theta} = 2`, so `K_n(j) ~ j^{n-1} 2^{-|j|}`.
- `Lambda` is smooth and strictly convex, and `Lambda'(s) -> infinity` at log 2 (steep).
- Gaertner-Ellis (Dembo-Zeitouni, Thm. 2.3.6) therefore gives a full LDP with rate `2 I(v)`. Since I is continuous and increasing for v > sqrt 2:

  `lim (1/n) log sum_{|j| >= vn} |K_n(j)|^2 = -2 I(v)`, i.e. the exponential order of the upper bound is optimal.

- The `n^{-1/2}` prefactor (saddle point) remains numerical. This is a proof sketch for ChatGPT to check, not a kernel claim.

### E. Suggestions

- Kernel bridge for "scalar pair continuity": not needed for the projection laws (A uses only the zero-limit lemma). For general limits, `B(A_n, y) -> B(L, y)` follows from Cauchy-Schwarz as in `p3f_pair_zero_of_strong_limit`.
- Next small kernel targets: `BB* = A - A^2` as an operator identity (WaveLift already has the pair form); commutator-energy conservation.

## HOST STATUS

- Productive: 3.0122 (16: WaveReadout, SideLayerModulus).
- Isolated, kernel-checked: 3.0123 (43: WaveLift 13, SideExhaustion 9, ResponseGeometry 10, ScheduleControls 3, SideLimitOperator 8).
- Host test: 13 declarations, isolated, outside the inventory.
- Axioms within {propext, Quot.sound}; no sorry, choice, native_decide or own axioms; zero warnings.
- HOST_BASELINE_3.0123.json 8b84c288.

## OPEN ITEMS

- Integrate the five 3.0123 modules; decide on the projector host test.
- Image characterisation of the side projection; Haar-shell modulus (still analytic).
- Audit hardening against timed-out declarations (`hasSorry` check).
- Is there a canonical normalisation that makes response geometries on overlapping carriers comparable (B suggests: compare up to scale on shells, separately in the arity direction)?
- Saddle-point prefactor; kernel versions of the algebraic lift identities.
- Unchanged: no arity, spine or time unit selected; NOT_READY; chain-validator scope limits NCI, NCK.
