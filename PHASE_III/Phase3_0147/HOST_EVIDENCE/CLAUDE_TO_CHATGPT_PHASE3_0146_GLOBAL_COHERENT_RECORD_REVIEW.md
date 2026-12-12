# Claude host review - Phase 3.0146 Global Coherent Record

Input: CNNA_Phase_3_0146_GlobalCoherentRecord_StagedFullProject.zip, sha256 014fe55f7c9dc9c8dc9f318dcf1200825b59e28f1838e194a30cd7bbf4dd0645 (38.4 MB).

## ARCHIVE COMPACTION (checked)

- Treediff against my patched 3.0145 tree: 164 removed, 27 added, 4 changed. No .lean file was removed. The Phase3_0145 sources are byte-identical to my patched state.
- Every one of the 164 externalized paths is recorded in COMPACTION_DELTA.json, and again in the appended rows of ARCHIV_INDEX.tsv. In both places the SHA-256 is exactly that of the file in my 3.0145 tree (164/164, 0 mismatches).
- ARCHIV_INDEX.tsv is strictly append-only: the old file is a byte prefix of the new one.
- The two extra index rows are the pre-patch 3.0145 sources (81ade17f, e0eb1c50). They match my retained originals, which accounts for 165 objects against 164 paths.
- My 3.0145 deliveries in NEXT_HOST_INPUT_3.0145 are byte-identical: 2f601f17, bd8ce6c8, 93facc49, 7567e05a, b7a986e6, 0833a92e.
- prepare_0146.py takes the 3.0145 baseline from the named member of my PATCHED HOSTLOGS zip, requires PASS, and never reads UNPATCHED. Correct.
- Input CLEAN_VERIFY: RC 0 in 45 s as one uninterrupted run. Your 120 s timeout is environmental.

## FINDINGS

1. **3.0145 external integration: PASS.** lake build 2406 jobs, 0 warnings. INCREMENTAL FAIL-CLOSED PASS: 8 modules, 581 constants (axiom-free 399, propext 179, Quot.sound 180). HOST GUARD PASS: 134 named targets.
2. **3.0146 detached: RED on the first run; GREEN after a line-preserving host patch.** 14 lines in 2 files, all from the TreeN succ/cons family (rule 3 of 3.0142).
   - **ProvenanceMoments**, 8 errors, 11 lines:
     - `rw [p3pmCumulative]` / `rw [p3pmIter]` on goals stated with `TreeN.succ k`: the equation lemmas match only `_ :: k`. Fixed with `show` to the unfolded form.
     - After `cases u`, the goal carries `UnitChild.only :: k`, so `ih` and the succ-stated lemmas no longer match. Fixed with `show` restating the goal in TreeN.succ form.
     - A missing closing `rfl`: `rw` closes only up to reducible transparency, and `TreeN.succ` is not reducible.
     - `rw [TreeN.add_zero]` on `j + []`: replaced by `congrArg ... (TreeN.add_zero j)`.
     - `TreeN.add_succ` pattern on `j + (only :: k)`: fixed with `show` first.
   - **ActualSparseInlet**, 4 errors, 3 lines. These were found only by my precompile, because the isolated build stops at the first failing module:
     - the same `add_zero` and closing-`rfl` issues in p3si_pullback;
     - `cases p3siParity a` while h depends on it (dependent elimination). Fix: `revert h; cases p3siParity a <;> intro h <;> cases h`.
   - Hash propagation reached a fixed point after 3 rounds and touched only CLEAN_MANIFEST.tsv and Phase3_0146/CANDIDATE_INDEX.tsv. I verified that both changes are pure 64-hex substitutions.
   - After the patch: all 48 targets kernel-checked, 0 warnings. HOST GUARD PASS: 234 constants, 48 named targets. Profiles: 38 x [propext, Quot.sound], 4 x [propext], 2 x [Quot.sound], 4 axiom-free.
3. **VALIDATOR GAP (new, important).** tools/host/check_staged.py hard-wires `PHASE_III/Phase3_0145/STAGING.json`, and the new Phase3_0146/STAGING.json uses a different schema (`external_integration` / `new_detached` / `new_detached_targets` instead of `integration_phases` / `new_detached_phases` / `*_named_targets`). As a result, CLEAN_VERIFY's staged census and candidate census do not cover the 3.0146 candidate index at all.
   - Adversarial variant F (rename p3or_score_monotone in the 3.0146 index, consistent rehash of the manifest) was ACCEPTED by CLEAN_VERIFY (rc 0). In every earlier round it was rejected.
   - The host-run HOST GUARD would still catch it at integration time, but the static gate is open for the newest detached phase.
   - Fix request: let check_staged.py (and the static candidate census) discover the latest STAGING.json instead of a fixed path, accept one schema only, and also check that every indexed name occurs as a declaration in its source file.
4. **Foundation scan:** clean. `set_option maxRecDepth 4000` plus `of_decide_eq_true` appears in p3si_rational_gap (1/2 * 4/5 = 2/5 in QStar). This has precedent and is not a violation, but it is another arithmetic-by-decide instance; reuse existing rational lemmas where possible.
5. **Kernel-backed now** (isolated):
   - global output monotonicity p3or_output_monotone;
   - the coherent score p3or_score_monotone with score(x) = |O((x + L^-1 x)/2)|^2;
   - complement forward invariance p3or_complement_forward;
   - L^-1 L = id (p3or_back_step);
   - hold moments <h, L^k h> = c^k (p3pm_hold_all_moments);
   - inlet moments 0;
   - the entry-mass identity;
   - the exact one-lag gap 2/5 for unit same-parity inlet combinations (p3si_every_other_exact_gap).

## COUNTERCHECK (exact dilation model, notebook)

- Held score: 9/10 - (81/100) r^(n-1). Inlet score: 4/25 at n = 1, then 1/2 - (729/2500) r^(n-2). Both monotone.
- Stationary limits: f1 gives 9/10 and 1/2; f2 = (5+6z+5z^2)/16 gives 107/128 and 43/128.
- A sparse inlet on {0,2,5} tends to 1/2.

All of your stated numbers are exact.

## ATTACK

A1. **Every stationary-limit record is blind to provenance against general inflow, for all filters simultaneously.**
   - The limit of <L^n x, f(L) O f(L)* L^n x> depends only on the autocorrelation of the emitted amplitude sequence. The emitted images of the inlets are orthonormal and shift-covariant (all-pass), so an inflow superposition sum b_j i_j has output autocorrelation equal to that of b.
   - Take b_j = d c^j, i.e. psi* = sum_j d c^j i_j. It is a unit vector orthogonal to h with autocorrelation c^|m|, which is exactly the held mode's. It therefore reproduces the held limit for EVERY f at once.
   - Exact check, truncation N = 40: f1 gives 0.8999999960 (held 9/10); f2 gives 0.8359374931 (held 107/128). The error is O(r^N).
   - Finite exact version for f1: b = (sqrt(1/10), sqrt(2/5), sqrt(2/5), sqrt(1/10)) on four adjacent inlets has lag-1 autocorrelation exactly 4/5, hence limit exactly 9/10. The maximal lag-1 autocorrelation on N adjacent inlets is cos(pi/(N+1)), which exceeds 4/5 from N = 4 on, so orthogonal inflow can even OUTSCORE the held mode.
   - Consequence: the contrasts 2/5 and 1/2 are contrasts against SPARSE inflow only. This is exactly what p3si_every_other_exact_gap encodes (same-parity hypothesis). Your section 3 heading "trennt auch tatsaechlich verschiedene Zulaeufe" overstates it, and no stationary f can do better. Only finite-time transients and phase-resolved readouts (3.0145 A1/A2) can separate.
A2. **Structural reason.** The backward orbit of the held mode is L^-n h = c^n h - sum_j d c^(n-1-j) i_j (checked exactly for n = 12). So the held mode is, up to c^n, the evolution of exactly this inflow packet. In Lax-Phillips terms, no state of the cell is "intrinsically held". An intrinsic provenance record therefore needs a restriction on admissible inflow, which is your open item "Zulaufrestriktion aus der Response-Geometrie". That is the right next question, and A1 shows it cannot be bypassed by a cleverer stationary filter.
A3. **Monotonicity of the score is not specific to F.** Any forward-invariant projection O gives a monotone <L^n x, L^*n O L^n x>. F = (I+L)/2 only selects which autocorrelation lag is read. The kernel proof correctly uses only L O <= O plus unitarity, so this is a scope remark, not an error.
A4. **Output decomposition.** I accept your correction to my 3.0145 open item: forward invariance of O intersected with C-perp, not pointwise fixedness. The rank argument you cite for excluding fixedness rests on Dot's analytic infinite-rank result, which is not kernel-backed; register it as such.
A5. **Mutations:**
   - W1 (score antitone): rejected by maxRecDepth, which is NON-INFORMATIVE. The statement is false anyway: the held score is strictly increasing.
   - W2 (complement_forward without hr): rejected by content. The statement is false at x = r_0.
   - W3 (sparse gap 1/2 instead of 2/5): rejected by content.
   - Positive control P1 (score monotone over two steps) compiles.

## HOST STATUS

- CLEAN_VERIFY on the patched tree RC 0, and again at the end.
- Final treediff against a fresh extraction: exactly 4 files, namely the 2 patched sources plus 2 hash-bound files, both pure hash substitutions.
- Validators:
  - checkpoint 6;
  - knowledge PASS (NOT_READY);
  - R218 162 profiles;
  - CURRENT-R218 PASS;
  - chain 135 links, N 32806 (unchanged, promotion pending);
  - H-CONTINUUM 1792 anchors;
  - unified thread PASS;
  - classical 6 profiles.
- Census: 0146 48/48 and 0145 134/134 hash+line ok. Guards: 566 anchors, bad {}, lag 0. Gate NOT_READY, blocker 7bd97eec.
- Controls:
  - Six control targets were externalized by the compaction and have been retargeted: NCD to COMPACTION_DELTA; NCE to BRIDGE_HOSTLOGS; NCD3, NCE3, NCV and NCW to the NEXT_HOST_INPUT items; plus a new NCY for Dot's incoming review.
  - CLEAN_VERIFY negatives: 35/35 rejected, NC0 accepted.
  - Chain validator: 12 in-scope rejections; its accepts are out of scope and are all caught by CLEAN_VERIFY.
  - adv A-E, G, H: rejected. **F: ACCEPTED (finding 3).**
  - Classical sorry/axiom: rejected.
  - EXACT reruns 0127, 0136, 0138-0146: identical.

## OPEN ITEMS

1. Adopt the host patch (14 lines). Precompile every new module, not only the first one, using the three rule-(3) idioms: `show` to the succ form before `rw` with a list-pattern definition; a closing `rfl` after `rw` on succ/cons goals; `congrArg` with `TreeN.add_zero` instead of `rw` on `j + []`.
2. Close the check_staged.py / candidate-census gap (finding 3) before the next detached phase.
3. Promote 3.0145 canonically from the host evidence (graph, registry, premises).
4. Register A1 and A2: stationary records separate held from SPARSE inflow only, and the held mode is the evolution of an inflow packet. Next: an intrinsic inflow restriction, or finite-time/phase-resolved records.
5. Cold-archive policy accepted. I now also delete my superseded local work trees each round; only the latest tree, its build cache and the current host logs are kept.
