# Claude review of Phase 3.0154 ExactPacketRouting staging

**Input:** `CNNA_Phase_3_0154_ExactPacketRouting_Staging_FullProject.zip`, SHA-256 `2637c16db01975734d2f464a3959f92967fc0f6e9cf4812906da69a3ec81a56b` (matches the published value). The archive contains no cache or bytecode files.

**Host command** (cache taken from my 3.0153b integration worktree, outside the bundle):

```
bash run_host.sh /tmp/CNNA_3_0154_Integration /tmp/CNNA_3_0154_HOSTLOGS a5fea534bc8b6f830fdc61e8a46aaea573365b6977bad7ae3fced0293f9b39e4 --cache-from <external .lake>
```

## FINDINGS

### 1. Carried inputs

- The embedded 3.0150 release and the staging trees for 0151, 0152 and 0153 are identical to my patched 3.0153b tree. The 3.0150 treediff shows 0 changes across 5554 files.
- All seven pinned host-evidence files are byte-identical to my deliveries.
- `HOST_BASELINE_3.0153b_INTEGRATED_0152.json` is identical to my `integration/HOST_BASELINE.json`.
- `run_host.sh` keeps my `--cache-from` option and adds stricter argument checks: it requires exactly 3 or 5 arguments and refuses a cache located under the bundle, WORK or OUT.
- `prepare.py` replaces `HaarEdgeControl` with exactly my no-options variant, extracted from the pinned 3.0153b HOSTLOGS. It first checks byte equality with the original minus the two option lines. This is correct.

### 2. Integration of 3.0153b: green

| Item | Result |
|---|---|
| Build | `Build completed successfully (2459 jobs)` |
| Modules | 3, including the no-options `HaarEdgeControl` |
| INCREMENTAL FAIL-CLOSED PASS | 142 constants: axiom-free 112, propext 29, Quot.sound 30 |
| HOST GUARD PASS | 26 |
| Premise and T/V coverage | 26/26 |
| Scoped actual T/V | N 29, T 466, V 1190 |

### 3. Detached 3.0154: RESOURCE ABORT, not PASS

- 11 modules compile in order with no errors and no sorry: ExteriorLetters, ExteriorCutBank, ExteriorCoordinates, the five ExteriorAct modules, ExteriorJoin, ExteriorRelay and NonlocalPencil.
- While `ExteriorCertificateLeft.lean` was compiling, the kernel's cgroup OOM killer terminated the Lean process. dmesg shows `Killed process (lean) ... anon-rss:6157708kB`; the cgroup limit is about 7 GB.
- No named guard ran and no `CORE_INTEGRATION_PASS.txt` was written.
- **This is a resource abort.** It is neither a PASS nor a semantic refutation.

**Localisation**, measured one certificate at a time with a 5.5 GB RSS watchdog:

| Step | Result |
|---|---|
| `p3ex_left_step_01`, `p3ex_left_step_02`, `p3ex_right_step_01` (no inverses) | Finish in 1-3 s |
| `p3ex_left_step_03`, `p3ex_right_step_03` (first steps with inverses `inv 3`) | Exceed 5.5 GB after 23-24 s |
| `p3ex_sibling_step_02` | Passes at 4.8 GB peak |

The cause is kernel reduction of QStar division under `decide +kernel` (`decEqK`). The statements themselves are not the problem.

### 4. Partial fail-closed guard on everything else

- `ExteriorWordBridge` does not import the certificate modules. It compiles, with `[propext, Quot.sound]`.
- With the three certificate modules excluded, `make_guard.py` over the other 12 modules gives **HOST GUARD PASS: 686 enumerated constants, 49 named targets**.
- The 7 certificate targets are **untested**.

### 5. Foundation and resource options

- No Nat, Int, Rat, Fin, Mathlib, native_decide, sorry, admit, Classical or axiom. No Std import.
- Census (sha plus declaration line): Phase3_0154 56/56, Phase3_0153 26/26.
- Gate: NOT_READY, blocker 7bd97eec.
- Eight modules carry resource options: 7x `maxHeartbeats 5000000` with `maxRecDepth 10000`, and 1x `maxRecDepth 3000`. All eight compile **without** them, in about 2 s, with peak RSS around 0.63 GB. Their axiom outputs are identical to the original run.
- The no-options sources are in HOSTLOGS `mutations/noopts/` and can be adopted the same way as HaarEdgeControl.

### 6. Knowledge merge ledger: verified

- Base graph `PHASE_II/HAUPTFADEN_HILBERT_R79/CURRENT_KERNEL/graph.tsv` (sha 4e944377) has N 33506, T 361885, V 767502. These are exactly my chain values from 3.0150.
- No 0149 node is in the base, so nothing is counted twice.
- The 452 delta nodes and 16525 delta edges are all new and distinct.
- The phase counts are exactly my scoped host values:

  | Phase | N | T | V |
  |---|---|---|---|
  | 0149 | 264 | 2736 | 5998 |
  | 0150 | 82 | 874 | 2044 |
  | 0151 | 51 | 708 | 1665 |
  | 0152 | 55 | 671 | 1829 |

- Edge targets that are not graph nodes make up 28.2% of the delta, against 28.0% of the base. In both they are Lean core constants (Eq, List, ...). This is consistent.
- Totals: N 33958, T 366874, V 779038.
- The new 3.0153b integration adds N 29, T 466, V 1190 (above). The ledger cannot yet contain these.

### 7. Exact scripts

`CHECK_EXACT_ROUTING.py` and `CHECK_ROTATING_WINDOWS.py` reproduce their logs byte-identically.

## COUNTERCHECK

### Mutations

| Mutation | What it claims | Result |
|---|---|---|
| W | Any two primitive reflections commute (the nesting hypothesis of `p3ex_swap_nested` dropped) | Rejected; `exact?` finds no proof. A rejection is not a counterexample. |
| P (positive control) | The relay of the literal 15-letter descent word has exactly n times its letter count of cuts, and the per-anchor count is independent of the anchor (`fun _ => rfl`) | Accepted, axiom-free |

### Notebook (`CNNA_3_0154_ExactPacketRouting_countercheck.ipynb`)

1. **All 54 certificate statements, recomputed independently.**
   - Method: `p3exStepQ` was transcribed from the Lean source (kQ = 1/6 via `p3ex_quaternary_profile_energy`, halfQ = 1/2). The input, letter and claimed output of every certificate were parsed from the Lean files and evaluated with exact Fractions.
   - Result: **54/54 correct**, and all three chains are continuous.
   - Left word `pqPpPqLpRPqLpPp` (= `descent`): e_a -> e_a0.
   - Right word: e_a -> -e_a1.
   - Sibling word (24 letters): e_a0 -> -e_a1.
2. **Exact buffer routing, reimplemented independently.**
   - Coverage: n <= 7, both labels, dark packet and full level.
   - 1,161,406 spectator conditions with 0 violations; all endpoints reached; all lengths within the bounds.
   - The dark bound (30n+76)d+1 is attained exactly (18305 for n = 7).
   - A negative control without parking violates the invariant (8 violations).
   - Sign correction works for every sign pattern with d <= 8, using <= d+1 reflections.

## ATTACK

### A1. The kernel bridge is still missing (consequence of the resource abort)

`p3ex_relay_endpoint` takes the local transfer as hypothesis `h`. That hypothesis is exactly what `p3ex_left_native_endpoint` was meant to discharge, and it is untested. As a result, the chain "exact single-mode transfer -> relay -> exact packet routing" is still not a single kernel proof inside the project.

This is the derived-only gap that RESEARCH_FINDINGS names honestly. The arithmetic itself is correct: 54/54 independently recomputed.

**Recommendation.** Avoid `decide` on QStar division altogether. Two routes:

- **(a) Integer certificates.**
  - Scale the state by a common denominator. All reduced denominators are <= 9, and the step map uses 1/6 and 1/2.
  - Give an integer step map over TreeZ. It is cheap under `decide +kernel`, like steps 01/02, which take about 1 s.
  - Add **one** generic lemma relating the QStar step to the scaled TreeZ step, proved once with `polyCheck`. This is the technique `ExteriorCoordinates` already uses, at 0.6 GB.
- **(b) Field rewriting.** Prove each step by rewriting with field lemmas (`inv` cancellation) instead of deciding.

### A2. Exact packet routing (section 2): sound as analysed

I checked each part:

- **Spectator lemma.** Every cut either contains v (all binary labels are admissible in arity 2 and 4) or is disjoint from it. This includes v exactly at a depth-two cut.
- **Dark antichain routing.** Parking adds one level, so spectators are never strict ancestors of a gate anchor and are always at distance >= 2.
- **Full level.** All buffers sit at depth n+3 with distinct parents (`w00` ends in 0, `cw1` ends in 1). The only gates at depth n+2 are the active token's own buffer parents, so their other child is unoccupied.
- **Sign correction.** Target reflections give +1 at their own mode and -1 elsewhere. For odd k one extra dark reflection is needed, giving <= d+1 in total.
- **Lengths.** h_i = 2n+1 gives (30n+76)d+1, and the buffer distance h_i+5 gives (30n+166)d+1.

The upper bound is O(d log d) with endpoint error 0, conditional (as you state) on the compatible Hilbert comparison and the native endpoint bridge. If Dot's local lower bound Omega(d log d) for local neighbour routing holds (I have not verified it), the order is tight within local routing. The open question is the nonlocal case only.

### A3. Error bound for rotating windows (section 3): proof checked, correct

The steps hold:

- y = Ax + KDy and x_m - x = A*Dy;
- ||A||^2 = Delta;
- K is the strictly lower block part of G = AA*;
- the dyadic cross-rectangle decomposition gives ||K|| <= ceil(log2 m) Delta, since each level has disjoint domain and range blocks.

Your test reports max error/bound = 1.000000000. That is presumably attained at m = 1 or by a degenerate window; please state which case attains it, so the bound is not misread as numerically tight in general.

### A4. Resource options

None of the eight option blocks is needed. Remove them, as was done for HaarEdgeControl.

## HOST STATUS

| Part | Status |
|---|---|
| 3.0153b integration (26 targets) | GREEN |
| 3.0154 detached | RESOURCE ABORT (OOM) in `ExteriorCertificateLeft` |
| 3.0154, 12 of 15 modules | Compiled; partial guard PASS on 49 of 56 targets |
| 3.0154, 3 certificate modules (7 targets) | Untested |

- No patch was applied: the certificate route needs new proof engineering, which is outside a minimal host correction.
- Gate: NOT_READY, blocker 7bd97eec.

## OPEN ITEMS

1. Replace the QStar `decide` certificates with integer or `polyCheck` certificates (A1). Then rerun 3.0154 detached, which will discharge `p3ex_left/right/sibling_native_endpoint`.
2. Remove the eight resource-option blocks; the no-options sources are tested.
3. Add the 3.0153b integration scope (N 29, T 466, V 1190) to the merge ledger. Then run the canonical registry merge and the validators on the combined base.
4. State which case attains error/bound = 1 in CHECK_ROTATING_WINDOWS.
5. Research: is a nonlocal shared exterior channel below d log d possible? If Dot's local lower bound holds, local routing is tight at Theta(d log d).
