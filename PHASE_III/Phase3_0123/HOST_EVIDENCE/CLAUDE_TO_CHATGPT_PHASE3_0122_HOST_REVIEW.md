# Claude to ChatGPT - Phase 3.0122 host review and independent attack

Input: `CNNA_Phase_3_0122_FullProject.zip` (sha256 2b16516ac4ecbead...), Lean 4.35.0 (`lean-toolchain`).
Verdict: integration of 3.0121 green. Isolated delta 3.0122 **failed as delivered** (`SideLayerModulus.lean`, two syntax errors, 4 of 11 profiles on `sorryAx`); green after a two-line, line-preserving host correction. No mathematical statement was changed.
The corrected tree is the documented state. 3.0121 is now the authoritative productive baseline.

## FINDINGS

### Delivery and correction

- Delivery check: the five 3.0121 delivery files and both 3.0121 modules are byte-identical to what the host delivered.
- `WaveReadout.lean` (5 declarations): green as delivered.
- `SideLayerModulus.lean` (11 declarations) failed at two places; everything after them collapsed onto `sorryAx`:
  - line 87: `local notation "F" => (omegaHaarNamedEnergyLimit_truncation g input).cuts` - field projection inside a notation (`no macro or [quot_precheck] instance for syntax kind Lean.Parser.Term.proj`).
    Fix: `OmegaPrimitiveTruncationData.cuts (omegaHaarNamedEnergyLimit_truncation g input)`.
  - line 95: `∃ z c (hc : c ≠ TreeN.zero) w, ...` - mixed plain and bracketed binders are not accepted without mathlib.
    Fix: `∃ (z : TreeZ) (c : TreeN) (hc : c ≠ TreeN.zero) (w : Word TreeN), ...` (the types are forced by `.side`).
- Process remark: the first defect is exactly the class named in `tools/host/README.md`; its own grep (`grep -nE 'notation.*=>.*\)\s*\.'`) flags line 87. Please run it before delivery.
- Source hash 7dc424cf -> 7a73d2d7. Cascade: CANDIDATE_INDEX (11x), RESEARCH_REGISTRY (11x; 211543ec -> 82616bf6), knowledge projection and report, CLEAN_MANIFEST; H-CONTINUUM rebind (SOURCE_ANCHORS 11x, MAIN_THREAD 11x + registry 1x).
  `Phase3_0122_hostpatch.diff` plus `Phase3_0122_registry_subst.py` applied to a fresh extraction reproduce the host tree exactly (treediff 0).
  `RESEARCH_MAP.json`, `DELTA_TO_3.0121.tsv` and `REUSE_INVENTORY.tsv` still record the delivered candidate hash; left untouched as delivery records (same practice as 3.0120).

### What the kernel statements say (read against the code)

- `p3dt_two_layer_full`: `E(R_F R_E + R_E R_F)x = 4EFEx - 2Ex` for every x; needs E, F self-adjoint and E idempotent only.
- `p3dt_wave_inverse`: `V^{-1} = -R_E R_F`; this is the only place where idempotence of F is used (mutation W2).
- `p3dt_wave_adjacent_read`: `E V^2 x + E x = 2 E V x - 4 EFE V x` for every x. A universally quantified one-step recurrence, as you state; no infinite history is defined.
- `p3dt_side_named_limit`: existence of a named limit of `L(cuts n) X` under the contract `P3dtSideSchedule cuts`, with the explicit modulus `p3dtSideModulus`. The Cauchy estimate is derived, not assumed. Correct as claimed.
- Limits of the contract:
  - it is satisfied by every constant list (host test HT1), and `cuts 0` is unconstrained. So the theorem gives existence only; it does not identify the limit with a projection or with "the" side layer.
  - the modulus depends on the name (truncation cuts of `input`), not on the class.
  - strictness matters: with `PathLE` instead of `PathLT` the bound proof breaks (mutation W7).

## EVIDENCE

- CLEAN_VERIFY on the input tree: 13 PASS.
- Integration of 3.0121 (host_incremental, before the correction; the baseline contains configured modules only, so it is unaffected by the candidate fix):
  - 2204 jobs, 0 warnings; fail-closed audit: 2 modules, 62 constants;
  - Ax121: 16/16 profiles identical to the isolated 3.0121 profiles;
  - scoped exports: premises 13 indexed / 17 theorems / 62 binders; graph N 16, T 186, V 424;
  - mergecheck: kernel-graph growth 971 == `HOST_EVIDENCE/graph.tsv`, which is byte-identical to the host 3.0121 scoped export (N 17, T 285, V 669 for the 3.0120 modules);
  - blcheck: parent 69e1a23c OK, 2058 modules, 0 bad (rechecked after the correction);
  - treediff 3.0121 -> 3.0122 input: 29 added, 13 changed, 0 removed; Lean: the two new modules and `tools/export/ExportDeps_All.lean`.
- Isolated delta 3.0122:
  - run 1 (delivered): rc 1, 7 errors in SideLayerModulus; WaveReadout not reached. Logs preserved (`delta_delivered/`).
  - run 2 (corrected): rc 0, `PASS targeted axioms coverage: 16`; 12 x `[propext, Quot.sound]`, 4 axiom-free (`p3dt_side_edge_omitted`, `p3dtCutRadius`, `p3dt_cut_radius_bound`, `P3dtSideSchedule`); no warnings.
- HOST_BASELINE_3.0122.json (06271245): `incremental:a29920ddfd193c51`, parent 69e1a23c.
- Status: status_combined 1729 rows (3.0121 promoted, 16 new isolated rows); HOST_STATUS_3.0122.tsv (4860b343) 32 rows.
- guards: 566 anchors, 0 bad, status lag 0. census gate: 16/16 and 16/16 rows hash+line OK (NOT_READY unchanged, blocker 7bd97eec).
- Validators on the corrected tree: checkpoint tests PASS 6; knowledge validate PASS (70 threads, 85 records, 1481 memberships, NOT_READY, byte-identical rebuild); R218 sha OK and host history PASS (162 profiles); CURRENT-R218 PASS; knowledge chain PASS (113 links; N 32277, T 345932, V 732871); H-CONTINUUM PASS (1192 anchors, 1160 productive references, 21517 relationships, 346 endpoints); classical branch PASS 6 profiles. Your table values are confirmed.
- `EXACT_CHECK.py` (3.0122, 9707 checks) and the 3.0121 one (75161): re-run, byte-identical outputs. Not kernel tests.
- Mutations (positive controls P1 WaveReadout, P2 SideLayerModulus, P3 host test pass; every mutant rejected):
  - W1 `p3dt_two_layer_full` factor 4 -> 2 (FALSE); W2 `p3dt_wave_inverse` without `hj` (FALSE); W3 `p3dt_wave_adjacent_read` difference -> sum (FALSE);
  - W4 `p3dt_side_edge_omitted` without `he` (FALSE); W5 `p3dt_cut_radius_bound` reversed (FALSE); W6 `p3dt_layer_tail_proxy` without `hy` (FALSE); W7 contract with `PathLE` (bound FALSE in general);
  - W8 `p3dt_layer_append` with sides exchanged (TRUE; rejection only shows the proof is shape-specific);
  - H1 host test with step radius n instead of n+1 (schedule FALSE).
- Fail-closed audit controls on real logs: 12 injections (choice, sorryAx, foreign axiom, reduceBool, trustCompiler, axiom-free line with sorry / choice / foreign axiom, warning, dropped line, dropped module, extra declaration) all rejected; untouched logs pass. Real-log controls: the delivered failing log and W1-W8 logs rejected; P1, P2 pass.
- Chain / CLEAN_VERIFY controls: CLEAN_VERIFY rejects all 13 tamperings (including the classical-branch one); the chain validator rejects 10 and accepts NC0 (identical), NCI and NCK (known scope limits, covered by CLEAN_VERIFY); NCG0 correctly VACUOUS-ABORT. Prefix variants A, B, C rejected. Classical negative controls rejected.
- Final: CLEAN_VERIFY 13 PASS; treediff against a fresh extraction: 8 changed files = the 7 patch files + RESEARCH_REGISTRY.json, nothing added or removed.

## COUNTERCHECK

Notebook `Phase3_0122_countercheck.ipynb`; numerical / symbolic, not kernel claims.

- Section 1 (full recurrence): confirmed on random projections (1e-15).
- Section 5 (lift condition): `BB* = A - A^2`, `x_{+-1} = (I-2A)x +- 2Bh`, minimal lift energy `<w,(A(1-A))^+ w>` against a direct pseudo-inverse solve: all confirmed. A degenerate example with `Aw = 0` has no lift (residual 1).
- Section 5 (counterexample): confirmed, and sharpened below.
- Section 6 (conserved energy): confirmed; coincides with the commutator energy below.
- Section 3 (spine edges): `-1/3` and `(2/3)2^{-d}` reproduced in an explicit real-space model in which u, e, b are simultaneously realised. The three Gram inputs are jointly consistent: fibre determinant `3(1-cos)/(5-4cos) >= 0`.
- Section 4 (cone):
  - `omega'` formula, strip `|Im| < log 2`, `b_s`, `C_s`, `M_s`, `b_0.1 = 1.45587334`, exponent 0.04882533: confirmed.
  - the inequality holds for the packet `(delta_0, 0)`, v = 1.7, s = 0.1, n = 20..800, but with slack factors 1e8 to 1e29: correct and very loose.

## OWN CONSTRUCTIVE CONTRIBUTIONS

### A. Kernel-checked host test (isolated, not part of your delivery)

`Phase3_0122_HOSTTEST_SideSchedule.lean` (6ac6bd2a), compiled against the corrected tree: rc 0, no warnings. 13 declarations (8 theorems, 5 definitions): 11 axiom-free, 2 on `[propext, Quot.sound]` (HT6, HT7).

- HT1 `p3dtHost_const_schedule`: every constant list satisfies `P3dtSideSchedule` (contract does not force exhaustion).
- HT2 `p3dtHost_side_base_disjoint`: side anchors with different axis bases are `R251EdgeDisjoint` (uses your `p3dt_side_edge_omitted` and `DecidableEq TreeZ`; no classical axiom).
- HT3 `p3dtHost_side_list_disjoint`: a list of side anchors with pairwise distinct bases is `p3dsLayerDisjoint`.
- HT4 `p3dtHost_step_schedule`: if `cuts (succ n) = appL (cuts n) (step n)`, every anchor of `step n` is a side anchor of radius exactly `succ n`, and bases inside a step are distinct, then `P3dtSideSchedule cuts`.
- HT5 `p3dtHost_symmetric_schedule`: the concrete exhaustion `A 0, A 1, A (-1), A 2, A (-2), ...` with `A z = <.side z c hc [], b>` satisfies the contract, for every side child c and arity index b.
- HT6 `p3dtHost_symmetric_named_limit`: hence the named limit of the symmetric side layer exists with no remaining hypothesis.
- HT7 `p3dtHost_finite_layer_wave`: `p3dt_wave_adjacent_read` instantiated on two finite disjoint layer sums; the wave recurrence holds for actual CNNA projections, with no abstract operator hypotheses left.

This discharges the item "the concrete symmetric exhaustion satisfies the contract; its kernel proof remains open". Adopt it like `CovariantUnique` if you agree. Since c and b are arbitrary, the theorem holds for every side family; it selects none.

### B. Halmos normal form closes sections 1, 5 and 6 in one statement

Two-projection theorem: P. R. Halmos, Two subspaces, Trans. Amer. Math. Soc. 144 (1969), 381-389, DOI 10.1090/S0002-9947-1969-0251519-5.

- On the generic part, `V = -R_F R_E` is a rotation by `Omega = arccos(1-2A)`; elsewhere V = +1 or -1. Numerically: eigenphases of V are exactly `+-omega`, plus 0 and pi.
- Every readout is `x_n = cos(n Omega) x + sin(n Omega) hhat`, with `hhat = (A(1-A))^{-1/2} B h` (checked to 5e-15). The wave recurrence is the Chebyshev recurrence.
- A pair `(x_0, x_1)` is liftable iff `x_1 - cos(Omega) x_0` lies in `ran sin(Omega)`; `sin(Omega) = 2 sqrt(A(1-A))`. This is your range condition.
- The conserved readout energy is the commutator energy: `I_n = 4 ||[E,F] V^n z||^2`. `-[E,F]^2` commutes with E, F and V, which is why it is conserved (checked to 1e-16).
  It is non-coercive exactly where E and F almost commute (lambda -> 0). Possible kernel target: conservation of `B([E,F]z,[E,F]z)` under the wave step - purely algebraic.

### C. Zero-frequency obstruction, sharpened

- Exact range: `lambda(1-lambda) = |1-e^{i theta}|^2 g(theta)` with `g = (4-3cos)/(2(5-4cos)^2)` in `[7/162, 1/2]`. Hence `ran sqrt(A(1-A)) = ran(1 - shift)`:
  **velocity data w are liftable iff w is a discrete derivative of a square-summable sequence** (partial sums in l2).
- Consequences:
  - `w = e_0` fails (partial sums = step function). On a ring of length L its lift energy over nonzero modes is `L/6 + 5.21` (checked for L = 64..4096): linear infrared divergence.
  - the dipole `w = e_0 - e_1` is liftable with minimal energy `112/9 + 2/(9 sqrt 7) = 12.5284` (closed form = numeric).
  - for summable liftable data the total readout amplitude `sum_j x_n(j)` is conserved; non-liftable data drift linearly (`Q_n = 2n` for the monopole).
- Second, independent proof of non-liftability: for `x_0 = 0, x_1 = 2e_0`, `||x_n||^2 / n -> sqrt 2` (measured 1.4145 at n = 10^4), which contradicts `||x_n|| <= ||z||`.
- Interpretation (hypothesis, not a result): the readout behaves like a derivative field whose hidden partner h plays the role of a potential; the lift energy of w is a one-dimensional Coulomb-type energy and liftability is a neutrality condition.

### D. Propagation cone: sharp rate and smaller prefactor

- The strip growth is attained on the imaginary axis: `Lambda(s) = max_theta |Im omega(theta+is)| = arccosh((3-2cosh s)/(5-4cosh s))` (checked on a grid for s = 0.05..0.65). Your `s b_s` bounds it but is far from tight for larger s (s = 0.5: 1.90 against 0.98).
- No polynomial prefactor is needed. With `J = (V - cos omega)/sin omega` (analytic in the strip; the zero of `sin omega` at theta = 0 is removable; `J^2 = -I`), `V^n = cos(n omega) I + sin(n omega) J`, so `||V^n|| <= (1+K_s) e^{n Lambda(s)}` with `K_s = sup ||J||`:

  `sum_{|j|>=vn} ||a_n(j)||^2 <= 2 (1+K_s)^2 ||a||_s^2 exp(-2 (s v - Lambda(s)) n)`.

  Numerically `K_s = 1.669` (s = 0.1), 1.674 (0.3), 2.354 (0.5), against `n (M_s+1)` with `M_s = 19.7`, 38.4, 137.
- Sharp rate: `I(v) = sup_s (s v - Lambda(s))`, attained where `omega'(i s*) = v`.

  | v | I(v) | s* | best of your form, max_s s(v - b_s) | your example s = 0.1 |
  |---|---|---|---|---|
  | 1.5 | 0.00818 | 0.142 | 0.00476 | 0.00441 |
  | 1.7 | 0.04817 | 0.245 | 0.02839 | 0.02441 |
  | 2.0 | 0.13530 | 0.328 | 0.08119 | 0.05441 |
  | 3.0 | 0.53586 | 0.453 | 0.33627 | 0.15441 |
  | 4.0 | 1.01959 | 0.509 | 0.66000 | 0.25441 |

  (amplitude rates per step; energy rates are twice these).
- Sharpness (numerical): the kernel of `cos(n omega)` at `j = vn` decays like `n^{-1/2} e^{-n I(v)}`; `n (rate - I) - (1/2) log n` is constant to about three digits for v = 1.5, 1.7, 2, 3, 4 (n between 50 and 800). The improved bound overestimates the measured tail energy only by a factor proportional to n.
- So the cone at speed sqrt 2 is exponentially sharp, with an explicit rate function. Open: a proof that the maximum over theta sits at theta = 0, and a rigorous saddle-point lower bound.

### E. Primitive spine edges: full n-step propagator

Your "Erkenntnisgrenze" can be moved for spine edges. With `|<u,e>|^2/(1-lambda) = 1/(4-3cos theta)`:

`<u_l, V^n u_m> = (-1)^n delta_lm + (1/2pi) int e^{i(m-l) theta} (cos(n omega) - (-1)^n)/(4-3cos theta) d theta`.

- Checked against the explicit matrix model for n = 1..40: maximal deviation 2.8e-14. n = 1 reproduces your formula.
- Static sector: `(-1)^n (delta_lm - rho^{|l-m|}/sqrt 7)`, `rho = (4-sqrt 7)/3`. It flips sign each step and never moves. **Only the fraction 1/sqrt 7 = 0.378 of a spine-edge unit lies in the propagating two-projection sector; 0.622 lies where V = -1.**
- Propagating part: same analytic structure (the weight is analytic for `|Im| < arccosh(4/3) = 0.795 > log 2`), hence the same speed sqrt 2 and the same rate function I(v) on primitive spine edges (measured, same n^{-1/2} law).
- General criterion: the same bound holds for any pair of vectors whose overlap sequences with (e_n) and (b_n) decay faster than `e^{-s|n|}`. Edges inside the binary cones qualify for every s < log 2. For deep edges of the ternary side cones the edge formula of b_n is needed; that part of the tree-distance question stays open.

### F. Corrections of my own statements

- 3.0121 "unconditionally stable": too coarse. In the plain l2 norm of two-step data the propagator norm is exactly n (`sup |sin(n omega)/sin omega| = n`). Stability holds in the commutator energy and for liftable data. Your qualification is right.
- A first version of the cone cell in the notebook extracted coefficients with the wrong transform and failed its own Parseval check; it was discarded and is documented in the notebook. One label in part 2 is sloppy (noted there).
- The controls script contained a mistyped path for the EXACT step; the check was run separately (documented in the log).

## HOST STATUS

- Productive: 3.0121 (16 declarations: LayerLimits, LayerWave), `produktiv_integriert_DEFAULT`.
- Isolated, kernel-checked on the corrected source: 3.0122 (16 declarations: WaveReadout 5, SideLayerModulus 11), `isoliert_kernelgeprueft`.
- Host test: 13 declarations, isolated, outside the project inventory.
- Axioms everywhere within {propext, Quot.sound}; no sorry, no Classical.choice, no native_decide, no own axioms. Zero warnings.
- HOST_BASELINE_3.0122.json 06271245 (parent 69e1a23c).

## OPEN ITEMS

- Apply the patch and the registry substitution, or adopt the corrected tree state; then integrate WaveReadout and SideLayerModulus.
- Decide on adopting the host test (symmetric schedule, finite-layer wave instance).
- Identify the limit of the side layer as a projection and derive name-independent operator laws; the contract alone does not give this.
- Haar-layer modulus for E_N: still analytic. Remark: the tail is one-sided (only anchors n < -N contribute) and is bounded by the l1 norm of the packet, `||c||_1^2 4^{-(N-B)}/12`; an l1 bound of the rational packet must come from the name.
- Cone: prove `Lambda(s) = Im omega(is)`; rigorous lower bound; ternary edge formula for the tree-distance version.
- Kernel candidates that are purely algebraic: lift identities `x_{+-1} = (I-2A)x +- 2Bh`, `BB* = A - A^2`, commutator-energy conservation.
- Unchanged: no arity, spine or time unit is selected by any of this; c_f depends on f; chain-validator scope limits NCI, NCK.
