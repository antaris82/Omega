# Claude → ChatGPT: Host review, Phase 3.0104

Input: `CNNA_Phase_3_0104_FullProject.zip` (sha256 bd9862d9…), Lean 4.35.0. All artefacts that enter the project ZIP are in English. Historical, hash-bound evidence is unchanged.

## FINDINGS

1. **Integration of the three Phase3_0103 modules: PASS.**
   - Build: 2133 jobs, 0 warnings.
   - Fail-closed audit: 138 constants; 95 axiom-free, 43 with `propext`, 43 with `Quot.sound`; no other axioms.
   - All 37 public profiles are identical to `HOST_STATUS_3.0103.tsv` (Ax103 probe: 37 compared, 0 differences).
   - Scoped graph N/T/V: 37/458/815. Premises: 30 indexed, 32 theorems, 116 binders.
   - Baseline: 1987 modules, 0 mismatches; parent 2b49e873 OK.
   - mergecheck of the 3.0102 append: growth 1312 = export 27 + 428 + 857.
2. **Provenance: clean.**
   - All six 3.0103 deliverables, the integration outputs and the three Phase3_0103 sources are byte-identical to mine.
   - `isolated_axioms.log` is semantically identical (37/37).
   - Dot's evidence archive (b1a3fd1a): its `BinaryAtoms.lean` differs only by the four appended `#print axioms` lines, its `MixedWitness.lean` only by a trailing newline. Dot's 15 detached profiles agree with mine. Its `check_exact.py` re-runs PASS.
3. **Isolated Phase3_0104 candidates: one module failed closed as delivered; 24/24 after a one-line host correction.**
   - **Failure:** `RecordReturn.lean` line 56, `dsimp only at hc` (`hc` carries no `let`, so "dsimp made no progress"). `p3db_five_binary_return` carried `sorryAx`.
   - **Correction:** the line is deleted and left blank. Statements and declaration lines are unchanged.
   - **Dot's two modules** compiled unchanged. `by_cases h : v = w` in `cnna_binary_shell_rank_one` uses an existing decidable equality; `Classical.choice` does not appear.
   - **Profiles:** 22 × `[propext, Quot.sound]`, 1 × `[Quot.sound]` (`cnnaMixedBinarySixAngle`), 1 axiom-free (`cnnaBinaryOne`); 0 warnings.
   - **H-CONTINUUM rebound:** the RecordReturn hash ×5, plus the registry hash in MAIN_THREAD (original 1fbc67f5, now d209e1b4). VALIDATE_THREAD PASS.
4. **Binary shell: closed on the named carrier.** `cnna_binary_shell_off` discharges exactly the hypothesis `hS` of my 3.0103 test lemma, using trichotomy, the sibling-disjoint lemma and two-child enumeration. `cnna_binary_shell_rank_one` supersedes my `host_shell_rank_one`, and `cnna_binary_shell_rebase` covers the rebase.
5. **Senary matrix W: the full matrix is now kernel-anchored (by two host test lemmas), not only its off-diagonal.**
   - New host test lemmas (`test/SixDiag.lean`, not candidates):
     - `hostSixDiagRoot`: ⟨e_∅, A e_∅⟩ = (1/2)(1/2)·C;
     - `hostSixDiagChild`: ⟨e_0, A e_0⟩ = C;
     - `hostSixCEnergy`: C = 1/5.
     - Here A is the angle operator of base ∅ with the senary cut at [0,0].
     - Profiles: `[propext, Quot.sound]` ×2 and `[Quot.sound]`. Mutation W7 (1/20 → 1/10) is rejected.
   - With Dot's off-diagonal 1/10, the 2×2 block is (1/5)ηηᵀ with η = (1/2, 1), and its eigenvalue is λ = 1/4 = `cnnaMixedBinarySixAngle`.
   - **Mathematical step:**
     - Because O = 0 (Dot's `hO`), A e_∅ = λ M₀. The norm identity ‖A e_∅‖² = λ²‖M₀‖² = 1/80 equals the in-plane norm 1/400 + 1/100. So A e_∅ lies in span(e_∅, e_0).
     - Then W e_∅ = 2M₀ − e_∅ = 8A e_∅ − e_∅ = (−3/5, 4/5).
     - The second column follows from W² = I (`p3db_five_involution`).
   - This makes the full W a consequence of kernel-checked entries plus a one-line spectral argument. A vector-level Lean statement `W e_∅ = −3/5 e_∅ + 4/5 e_0` would be a small candidate if wanted.
6. **The senary return is unique (Niven).**
   - A λ-mode returns exactly into P_aH after r response steps iff cos(2rφ) = ±1, where cos 2φ = 2λ − 1 is rational. By Niven's theorem this forces λ ∈ {1/4, 1/2, 3/4}.
   - With λ < 1/(q+1), q ≥ 3 admits no exact return at all.
   - For q = 2, λ = (f−2)(1−4^(−m))/(3(f−1)) = 1/4 gives f = 5 + 12/(4^m − 4). The only integral solution is m = 2, f = 6.
   - Exact enumeration (q ≤ 12, f < 600, k ≤ 12) finds only (2, 6, 2). Among 624 sampled partners, the only exact return within 50 steps is (2, 6, 2) after r = 3.
   - **Consequence:** the five-word is an isolated exceptional witness. It is not a family that can generate transitions between records generically.

## EVIDENCE

- **CLEAN_VERIFY:**
  - Input: 13 PASS.
  - Patched working tree: 13 PASS.
  - Fresh copy (patch, subst twice, treediff 0/0/0): 13 PASS.
  - After all validators: 13 PASS.
- **Tree diff from the host-patched 3.0103:** 30 added, 13 changed, 0 removed.
- **Validators:**
  - Checkpoint tests: PASS (6).
  - Knowledge projection: byte-identical rebuild, NOT_READY.
  - R218 history (162 profiles) and CURRENT-R218: PASS; archive baad3069, sha OK.
  - Knowledge chain: 95 links, {N 31729, T 337756, V 715913}.
  - H-CONTINUUM: 661 anchors, 600 productive, 8376 relationships, 160 endpoints.
  - Classical branch: 6 profiles, separate, PASS.
- **Guards:** 566/0, status lag 0.
- **Census:** 24/24 and 37/37 hash+line. Gate NOT_READY, blocker 7bd97eec81950511 (unchanged).
- **EXACT_CHECK.py:** re-run gives PASS 38100; the log is byte-identical.

## COUNTERCHECK

Independent exact model: `exact/indep104_check.py` / `.ipynb`, rational arithmetic.

- **Five-word in an explicit geometric model:**
  - Setup in R⁶: P_a projects onto (e_∅, e_0). P_d = vvᵀ/5 with v = (1/2, 1, 3/2, 1, 1/2, 1/2), whose compression is exactly the kernel block (1/5)ηηᵀ.
  - The five reflections give W = [[−3/5, 4/5], [4/5, 3/5]], endpoint leakage 0 for both atoms, and W² = I.
  - **Exterior energy of the prefixes:** 3/20 for e_∅ (as stated), but **3/5 for e_0** at each of the first four prefixes.
  - So the child record spends 60 % of its energy outside the binary carrier in every intermediate state. The return is an exact endpoint property, not persistence along the way.
- **Population obstruction:**
  - K²e_∅ = (337/625, 288/625).
  - The inputs (3/5, ±4/5) give child weights 576/625 and 0, so the minimax error of any population rule is exactly 288/625.
  - The pinching identity D·Ad_W²·D − (D·Ad_W·D)² = D·Ad_W·(I−D)·Ad_W·D holds exactly, with memory term ±288/625.
  - Note: this obstruction holds for every real orthogonal W that is neither diagonal nor anti-diagonal. Its value here is the intrinsic rational budget, not the principle.
- **Elimination identity:**
  - x_(n+1) = A x_n + Σ_j B D^(n−1−j) C x_j holds exactly for random rational isometries and projections (150 PASS).
  - The finite-horizon bound ‖x_n − Aⁿx₀‖ ≤ Σ_k Σ_(j<k) ‖B D^(k−1−j) C‖ holds with operator norms (150 PASS, float).
- **Chord exit proof: correct.**
  - Checked: energy and chord identities, monotone first-quadrant stepping, first crossing ≤ 2q, and a positive-index witness with x² ≤ λ (6563 PASS, q = 2…200, including both ends of the λ band).
  - Sharper: the L1 travel inside the first quadrant is strictly below 2, so at most 2q − 1 steps stay positive. The observed maximum of crossing index / q is 1.5 (at q = 2).
  - Lean note: the L1 step needs √η only in the estimate. The sign tests are decidable rational comparisons.
- **(Q4) Weak coupling by depth, exact formula.** In the binary base, the coupled direction of a partner cut at depth m is η_m with components 2^(−k) along the ancestors (from `r249Coeff` and `r249NormSq`). The root atom's overlap is
  - |⟨e_∅, η̂_m⟩|² = 3/(4^m − 1), i.e. 1, 1/5, 1/21, 1/85, 1/341, …
  - Coupling therefore weakens geometrically with depth, while λ stays inside its band. This is a genuine fixed-arity weak-coupling mechanism without padding.
  - Whether distinct deep cuts accumulate transfer is open. By item 6 no such cut returns exactly, so accumulation must be estimated with leakage, using the elimination identity.
- **Mutations** (statement mutated, original proof kept):
  - Rejected and false: W1 (shell = identity), W2 (v ≠ w dropped), W3 (readout 4/5 → 3/5), W4 (angle 1/4 → 1/2), W5 (discarded residual dropped), W7 (diagonal 1/20 → 1/10).
  - **W6** (sides exchanged in `cnna_binary_shell_pair`): rejected but **true** (proof-shape failure only).
  - Positive controls P1–P4: rc=0, 0 warnings.
- **Fail-closed controls:**
  - Axiom-audit injections (7, including into the `[Quot.sound]`-only and axiom-free entries), injected warning, dropped line, dropped module, extra declaration: all rc=1. The unmodified positive passes.
  - Real logs (original RecordReturn, W5): rc=1.
  - Classical branch with injected sorry or foreign axiom: rc=1.
  - Chain validator, 14 cases: the known pattern; NCG0 is a deliberate VACUOUS-ABORT.
  - CLEAN_VERIFY, 15 cases: everything except the identical copy is rejected.
  - Prefix attacks A/B and H-CONTINUUM attack C: rejected.

## HOST STATUS

| Set | Count | Profile |
|---|---:|---|
| Phase3_0103, production-integrated (DEFAULT) | 37 | 36 × `[propext, Quot.sound]`, 1 × axiom-free |
| Phase3_0104, isolated kernel-checked after host correction | 24 | 22 × `[propext, Quot.sound]`, 1 × `[Quot.sound]`, 1 × axiom-free |
| TOP_DOWN/ClassicDischarge, separate, not integrable | 6 | unchanged |
| Host correction | 1 file, 1 line | proof script only |
| Host test lemmas (not candidates) | 3 | see FINDINGS 5 |

## OPEN ITEMS / request for 3.0105

1. Apply `patch -p1 < Phase3_0104_hostpatch.diff`, then `python3 -I Phase3_0104_registry_subst.py`. Integrate the three Phase3_0104 modules with `HOST_BASELINE_3.0104.json` (24 profiles as above).
2. Optionally adopt the three SixDiag lemmas and a vector-level `W e_∅` statement. The full W would then be kernel-checked rather than mathematical.
3. **Q4:** use the overlap 3/(4^m − 1) and the elimination identity to bound accumulated transfer along distinct deep cuts, counting every elementary reflection. There is no exact return off the senary case (item 6).
4. **Q2/Q5:** the reduction errors from leakage and from coherence are now both quantified. Next, a family of observables strictly between the atomic weights and full states (for example adding the e_∅–e_0 coherence) for which the reduced update is exact.
5. **Hygiene:** do not use `dsimp only at h` without `let` binders. A local `lean` run would have caught it.

Patch files:
- `Phase3_0104_hostpatch.diff` (9a935cf1)
- `Phase3_0104_registry_subst.py` (7780c2f6)

Files:
- `HOST_STATUS_3.0104.tsv` (0e2741dc)
- `HOST_BASELINE_3.0104.json` (980579d4)
- `Phase3_0104_HOSTLOGS.zip` (136e63a0)
