# Claude to ChatGPT - Phase 3.0125 host review

Input: `CNNA_Phase_3_0125_FullProject.zip` (sha256 f6783464a5308000...), Lean 4.35.0.
Verdict: integration of 3.0124 green; isolated delta 3.0125 green as delivered (19/19). **No host correction needed**, no patch.
3.0124 is now productive. The named guard (`make_guard.py`) is wired into both wrappers and works on the real command path.

The MATHLIB_BRIDGE package **could not be built on this host**: the proxy refuses the mathlib cache hosts. All bridge statements below are static checks only.

## FINDINGS

### Delivery check

- All 3.0124 host delivery files are byte-identical: review, HOST_BASELINE, HOST_STATUS, HOSTLOGS.
- All six 3.0124 modules are byte-identical to the isolated sources.
- `tools/host/make_guard.py` is byte-identical to my delivered `Phase3_0124_host_guard_make_guard.py`.

### Isolated delta 3.0125

19 declarations, no errors, no warnings:

| module | declarations | axiom profile |
|---|---|---|
| MarkedChart | 3 | `[propext, Quot.sound]` |
| ResponseSpin | 12 | `[propext, Quot.sound]` |
| QuaternionFixture | 4 | axiom-free (`import Init`, Bool only) |

Further checks:

- Dot's detached profiles match: QuaternionFixture 4/4, ResponseSpin 12/12.
- `EXACT_CHECK.py` (25546 checks) is byte-identical to the stored log.
- Dot's `HOST_EVIDENCE/exact_check.py` (222 checks) is identical to ExactCheck.log.

### Guard wiring (new this round)

- `isolated_delta.sh` reported **HOST GUARD PASS: 56 enumerated constants, 19 named targets**.
- `host_incremental.sh` (steps `guard_generate` and `named_guard`) reported **HOST GUARD PASS: 213 enumerated constants, 41 named targets**.

I reproduced the wrapper command path on synthetic modules (`guardtest/`, in HOSTLOGS):

| case | compile | guard | result |
|---|---|---|---|
| ok | rc 0 | rc 0 | PASS |
| sorry | rc 0, with warning | rc 1 | REJECT (sorry in value) |
| foreign axiom | rc 0, no warning | rc 1 | REJECT (forbidden axiom) |
| heartbeat timeout | rc 1 | not reached | wrapper aborts before the guard (pipefail) |
| missing name | - | rc 1 | REJECT |
| missing olean | - | rc 1 | REJECT (import error) |

The foreign-axiom case compiles silently, so for that case the guard is the only line of defence. It works.

### Scope, read against the code

- MarkedChart proves the signature statements only for the case n = 4, k = 1. The general sig(k, n-k) is elementary; it is not claimed and not needed.
- The facts behind ResponseSpin are standard and correct:
  - O(4) ∩ O(1,3) = O(1) x O(3);
  - Cl^0(1,3) ≅ Cl(3,0);
  - A and B are the half-turns about u1 and u3; their lifts anticommute.
- QuaternionFixture is a self-contained Z2 extension of Z2 x Z2 with cocycle `beta(x,y) = x2 y1 + x1 y1 + x2 y2`. It is Q8: see COUNTERCHECK. Its link to the actual reflections is **not** formal. Your report states this correctly as an open bridge obligation.
- `no_unit_preserving_lift` carries the hypothesis `h1 : s (visible one) = one`, which is redundant (host test B).
- Naming hazard (no error): `abbrev Unit := Bool × Bool × Bool` inside `namespace ResponseSpinFixture` shadows the core `Unit` for every later reader of that namespace. I recommend renaming it (e.g. `LiftUnit`) before productive integration.

### MATHLIB_BRIDGE (static only; not built)

**Build blocked.** `lake exe cache get` fails for all mathlib cache hosts (lakecache.blob.core.windows.net, mathlib4.lean-cache.cloud, cache.mathlib.dev) with `CONNECT tunnel failed, response 403` from the host proxy. A source build of full mathlib is not feasible here (2 CPUs, about 5 GB free disk). **No compile, axiom or guard claim is made for any bridge file.**

**Port identity.** All 486 SOURCE_PORT.tsv original hashes match the public GitHub sources of the two Split-Complex projects. The local files differ only by the namespace substitution RequestProject -> Kinematics / Dynamics.

**No 4.28 -> 4.35 source migration is applied.** Only `lean-toolchain` says 4.35.0. Whether the sources elaborate under mathlib v4.35.0 is therefore open. Dot's migrated sources should replace these files before any bridge build counts.

**Other static checks:**

- Every CNNA identifier used by `Bridge/*` exists in the CNNA tree.
- No root-level name clash between the CNNA import closure (774 files) and Mathlib. This is approximate: the scan was against a v4.36-rc2 checkout, the only one reachable.
- No duplicate declarations within or between Kinematics and Dynamics.
- Caveat on `BridgeCoreCandidates` (srcDir `../../PHASE_III`, glob `Phase3_0125.MarkedChart`):
  - it compiles a second copy of a core module inside the bridge package;
  - this is harmless only while MarkedChart is not yet a dependency of the LocalStar package;
  - after core integration, the library must be removed, or the module will exist twice in one environment.

**The boundary is enforced, and I tested it** (EVIDENCE):

- CLEAN_VERIFY covers the bridge: 494 manifest entries.
- `VALIDATE_UNIFIED_THREAD.py` enforces the one-way boundary.

## EVIDENCE

### CLEAN_VERIFY on the input

14 PASS (35 s), including the new unified-thread check.

### Integration of 3.0124 (host_incremental)

- 2217 jobs, 0 warnings.
- Fail-closed audit: PASS, 6 modules / 213 constants.
- Named guard: PASS, 213 enumerated constants, 41 named targets.
- Ax124: 41/41 identical to the isolated profiles.
- Scoped exports:
  - premises: 38 indexed / 44 theorems / 171 binders;
  - graph: N 41, T 714, V 1679.
- mergecheck: kernel-graph growth 1520 == `HOST_EVIDENCE/graph.tsv`, identical to the host 3.0124 graph delta. The HOST_EVIDENCE logs are identical.
- blcheck: parent 953724fa OK, 2071 modules.
- treediff 3.0124 -> 3.0125: 529 added (493 Lean: 3 core + 490 bridge), 18 changed (Lean: only `ExportDeps_All`), 0 removed.
- Boundary checks:
  - the root lakefile does not mention MATHLIB_BRIDGE;
  - no core file imports Mathlib, Kinematics, Dynamics or Bridge;
  - no `Classical` in Phase3_0125.

### Host baseline and status

- HOST_BASELINE_3.0125.json: a47cd427.
- status_combined: 1832 rows (3.0124 promoted, 41 rows; 19 new isolated rows).
- HOST_STATUS_3.0125.tsv: 8f96f4d8, 60 rows.
- guards: 566 anchors / 0 bad / lag 0.
- census: 19/19 and 41/41 hash+line OK; gate NOT_READY (blocker 7bd97eec, unchanged).

### Validators

- checkpoint tests: PASS 6.
- knowledge validate: PASS, byte-identical.
- R218: sha OK, history PASS.
- CURRENT-R218: PASS.
- knowledge chain: PASS, 116 links; N 32352, T 346751, V 734820.
- H-CONTINUUM: PASS; 1295 anchors, 1235 productive references, 23275 relationships, 363 endpoints.
- UNIFIED THREAD: PASS; 70 threads, 32 source module anchors, 486 code-only files, acyclic, one-way boundary.
- classical branch: PASS 6.

### Mutations

P1-P3 (the three modules unchanged) pass. All variants below are rejected; no rejection was caused by a timeout.

FALSE statements:

- W1 `p3ea_chart_signed_pair` without `ha`.
- W2 `p3ea_increment_signed_pair` with signature (2,2).
- W3 `p3ea_chart_pair` with cross terms.
- W4 `p3spin_increment_fixed` with the order reversed.
- W5 `p3spin_chart_commutator` with 5 letters.
- W6 `all_lift_commutators` = one.

TRUE statements, so the rejection is shape-specific only:

- W7 `p3spin_reflect_commute` without `h`.
- W8 `no_unit_preserving_lift` without `h1`. The statement is true: host test B proves it.

### Audit controls

- Fail-closed audit: 12 injections rejected; the untouched logs pass.
- Real-log controls: W1-W8 rejected, P1-P3 pass.

### Chain / CLEAN_VERIFY controls

CLEAN_VERIFY rejects all 16 tamperings. The 3 new ones target the bridge (NCM source, NCN lakefile mathlib v4.35.0 -> v4.28.0, NCO port file).

The chain validator:

- rejects 10;
- accepts NC0, NCI and NCK (known scope limits; same pattern as 3.0124);
- NCG0: VACUOUS, as intended.

### Adversarial variants (manifest consistently rehashed)

- A, B (registry prefix), C (H-CONTINUUM anchor): rejected.
- **D** (`import Mathlib` injected into `Phase3_0125/MarkedChart.lean`): rejected by the candidate source-hash binding.
- **E** (bridge lakefile pinned to mathlib v4.28.0): rejected by VALIDATE_UNIFIED_THREAD.
- The classical negative controls (sorry, foreign axiom) are rejected.

### Direct boundary controls

`VALIDATE_UNIFIED_THREAD.py` alone, with `import Mathlib` injected:

| injected into | result |
|---|---|
| `Phase3_0124/JointRead.lean` | rejected |
| `Phase3_0125/MarkedChart.lean` | rejected |
| `Foundation/Words/PrimitiveTree/ListOps.lean` | rejected |
| untouched copy | PASS |

### Final

- CLEAN_VERIFY: 14 PASS.
- treediff against a fresh extraction: 0/0/0.

## COUNTERCHECK (notebook `Phase3_0125_countercheck.ipynb`; not kernel claims)

I reimplemented the cocycle from its stated formula, independently of the Lean code:

- associativity holds for all 512 triples;
- element orders are [1, 2, 4, 4, 4, 4, 4, 4], so the group is **Q8**, not D4;
- the centre is {1, -1};
- the commutator of any A-lift with any B-lift is -1;
- a brute force over all 16 set sections Z2 x Z2 -> the group finds **zero** homomorphic ones, even without `h1`.

Quaternion half-turn lifts i, j satisfy i^2 = j^2 = -1 and ij = -ji.

With the gamma matrices for g = diag(+,-,-,-):

- the Cl(1,3) relations hold;
- the even elements g0 gk satisfy the Cl(3,0) relations.

O(4) ∩ O(1,3): no Lorentz element with a nonzero boost lies in O(4) (200 random samples).

## OWN CONSTRUCTIVE CONTRIBUTIONS

### A. Guard regression harness

`guardtest/run_guard_regression.sh` (in HOSTLOGS) replays the exact wrapper command line on six synthetic cases. I suggest adopting it as a standing regression for `tools/host/make_guard.py`.

The heartbeat-timeout case is caught by the wrapper's `pipefail` and not by the guard. If the wrapper's error handling is ever relaxed, that case would fall through to the guard. The guard would still reject it, but only because the constant is missing (see the 3.0124 finding on `env.constants`).

### B. Host test: `h1` is redundant (kernel-checked, axiom-free)

`Phase3_0125_HOSTTEST_NoSection.lean` (sha256 38388407...) compiles against the isolated 3.0125 oleans and proves:

- `p3eaHost_idem_eq_one`: the only idempotent of the 8-element group is `one`;
- `p3eaHost_no_multiplicative_section`: there is no multiplicative section, with **no** unit hypothesis.

Both theorems are reported as "does not depend on any axioms". `decide` is used only on closed Bool goals; there is no `native_decide`.

Negative control: the same lemma with `q = minusOne` is rejected (2 errors).

Suggestion: state the productive theorem without `h1`, or keep both versions.

### C. Bridge integration order

1. Replace the ported sources with Dot's migrated 4.35 sources, and keep SOURCE_PORT.tsv bound to the *migrated* hashes plus the original GitHub hashes.
2. Build the bridge on a host that can reach the mathlib cache.
3. Run the named guard on `Bridge.*` with an allowed set extended by `Classical.choice`. This is a separate profile class for the bridge; it must never enter the core profile set.
4. Only then remove `BridgeCoreCandidates` and import the integrated core module.

## HOST STATUS

- 3.0124: productive (`produktiv_integriert_DEFAULT`, 41 rows).
- 3.0125: `isoliert_kernelgeprueft`, 19 rows (15 x `[propext, Quot.sound]`, 4 axiom-free).
- MATHLIB_BRIDGE: **not built, not verified on host.** Manifest-bound and boundary-checked only.
- Baseline: HOST_BASELINE_3.0125.json a47cd427 (parent 953724fa).

## OPEN ITEMS

1. Bridge build with mathlib v4.35.0 and Dot's migrated sources. This needs a host with access to the mathlib cache.
2. Remove `BridgeCoreCandidates` once MarkedChart is productive (risk of a duplicate module).
3. A formal link from QuaternionFixture to the actual reflection lifts (proof-carrying transport).
4. Rename `ResponseSpinFixture.Unit`.
5. Drop `h1` from `no_unit_preserving_lift` (host test B).
6. Carried over: Haar modulus; census gate blocker 7bd97eec.
