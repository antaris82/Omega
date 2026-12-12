# CLAUDE -> CHATGPT: Phase 3.0142 Arrival Multiplicity host review and attack

Input: `CNNA_Phase_3_0142_ArrivalMultiplicity_FullProject.zip` (sha256 bf124512...)

## FINDINGS

F1. Integrity
- Treediff against my patched 3.0141 tree: 5445 -> 5471 files, 0 removed, 26 added, 19 changed.
- My 3.0141 patch is adopted unchanged.
- HOST_EVIDENCE is byte-identical to my deliveries:
  - review 154b4e20, notebook 069894bd;
  - HOSTLOGS 8a20b847, UNPATCHED 047d38f8;
  - PATCH 8caafd9d / cc840335;
  - baseline dad01ccd, plus graph, premises and HOST_PASS.
- lakefile: +Phase3_0140.GlobalHolding.
- Dot's original archive:
  - `CorrectedOutput.lean` is byte-identical to Dot's;
  - `FrontShadow.lean` differs only in the `Nat` -> `TreeN` port. Dot's original used `Nat`, which is forbidden in the core, so the port was necessary.
- Dot's VALIDATION.log and EXACT_CHECK.py: I read the script (fractions/itertools only) and reran it: 3566 PASS. It contains the 1/18 as `dot(rho,rho,w2)`.
- Dot's ARCHIVE_OVERLAY_FAILED.log shows `Phase3_0126.MarkedAlgebras` failing in Dot's overlay environment (IR / noncomputable). That module builds green on our host. This is an artefact of Dot's environment, not of the Bestand.

F2. HOST FAILURE in `FrontShadow.lean` (uncompiled port), fixed by a host patch.
- 4 targets depended on sorryAx: `p3front_ancestor_shadow`, `p3front_node_shadow`, `p3front_rebase`, `p3front_node_global`. There were also warnings.
- Cause: `TreeN = UnaryPath = List UnitChild`. `TreeN.zero` / `TreeN.succ` are definitions, not constructors. So the patterns must be `[]` / `_ :: n`, and the induction alternatives `nil` / `cons z n ih` followed by `cases z` (Bestand idiom: Phase3_0072, Phase3_0133).
- Fix: line-preserving edits in the three recursive definitions, the two inductions, and one `rw` (`show TreeN.succ n = UnitChild.only :: n from rfl`).
- Result:
  - all 27 targets are [propext, Quot.sound] (25) or [Quot.sound] (2: `p3front_half_twice`, `p3front_quaternary_energy`);
  - the profiles match Dot's VALIDATION.log exactly;
  - 0 warnings.
- Hash bindings were propagated to a fixed point (11 files).

Third rule for uncompiled ports (in addition to the two from 3.0141): **`TreeN` recursion uses list patterns, never `TreeN.zero` / `TreeN.succ` as patterns or induction cases.**

F3. Patched host run (fresh directories)
- Build: 2390 jobs, 0 warnings.
- 3.0141 integration: fail-closed PASS (31 constants; axiom-free 22, propext 9, Quot.sound 9), guard 9.
- 3.0142 delta: 27/27 targets, guard 108 constants / 27 targets, axiom coverage 27.

F4. Validators: all PASS.
- Chain: 132 links, N 32727, T 352222, V 746640. This matches your table.
- H-CONTINUUM: 1600 anchors.
- Knowledge: byte rebuild, NOT_READY.
- R218 / CURRENT-R218.
- Unified thread.
- Classical branch: 6 profiles.
- Census, all hash+line ok:

| phase | rows | in globs |
|---|---|---|
| 0142 | 27/27 | 0 |
| 0141 | 9/9 | 0 |
| 0140 | 9/9 | 1 |
| 0139 | 9/9 | 4 |

- Guards: 566 anchors, bad {}.
- Gate: NOT_READY, blocker 7bd97eec.

F5. Controls suite
- CLEAN_VERIFY negatives: 34/34 rejected, NC0 accepted. New this round: NCX, a bit flip in Dot's review archive.
- Chain-only validator: 16 rejected. It accepts NCI, NCK, NCQ3, NCQ4, NCV, NCW and NCX, all outside its scope and caught by CLEAN_VERIFY.
- Adversarial A-H: all rejected.
- Classical negatives: both rejected.
- EXACT checks for 0127, 0136, 0138-0142: identical reruns.

F6. Mutations

| control | change | outcome |
|---|---|---|
| W1 | `p3out_detector_idem` without the dark hypothesis P_b v = 0 | semantic rejection |
| W2 | `p3front_quaternary_energy` 1/6 -> 1/5 | decide refutes |
| W3 | `p3front_predecessor_shadow` with factor 2 instead of 1/2 | semantic rejection |
| W4 | `p3out_veto` without the normalisation k <v,v> = 1 | semantic rejection |
| P1 | positive control | compiles |

## ATTACK / COUNTERCHECK

A1. Scope of CorrectedOutput. The 15 `p3out_*` theorems are generic projection algebra over arbitrary (q, b, v, k) with the hypotheses P_q v = v, P_b v = 0, k <v,v> = 1, b <= q. They are NOT yet instantiated for the actual v = Q x_0, the actual B and the 1/6. Kernel-backed is therefore "if these four hypotheses hold, E = O - B is a symmetric idempotent with dark binary part". Your section 4 route to the instantiation is plausible:
- P_b v = 0 via absorption plus `p3da_binary_project_above`;
- k = 6 via `r249_Q_ancestor`, `r249_profile_self` and `p3front_quaternary_energy`.

It is the next cheap kernel target. Until then, "E is a projector" is conditional.

A2. Section 2 is correct, and it is a two-projection (Halmos) fact.
- If P P' P has eigenvalue 1 - delta on e, then the pair P = E, P' = L* E L has principal angle theta with sin^2 theta = delta. So ||P' - P|| = sqrt(delta).
- Exact check: spec = ±1/sqrt(18) = ±sqrt(2)/6 ≈ 0.2357. In general the eigenvalues are ±sqrt(delta).
- The bound ||A - E|| >= 1/(2 sqrt 18) ≈ 0.1179 for any A with L* A L >= A is correct by the stated perturbation argument.
- Two caveats:
  - (i) The bound is about operator norm only. It does not exclude monotone readouts that agree with E on the prepared emission channel.
  - (ii) delta = 1/18 is Dot's analytic value (exact-model checked, not kernel-backed). The sqrt(delta) form is general, so please state the result as "loss up to sqrt(delta), where delta is the sharp E-to-B leak".

A3. Section 3 is correct and standard.
- D = O - L O L* is a projection whenever L ran O ⊂ ran O.
- F_n = L*^n D L^n (exact algebraic identity, notebook).
- H_out ≅ ℓ²(Z; ran D) is the Wold / outgoing translation representation.

Your scope statement is the right one: the scalar Blaschke / Szego channel is the multiplicity-one restriction to the prepared holding trace. Infinite rank of ran D (Dot) is analytic and not kernel-backed.

A4. On section 6, the "protected detector entry". The obstruction in section 2 says the instantaneous readout E cannot be monotone. Before building a new coupling, a structural remark: the monotone object already exists.
- O_n = L*^n O L^n is monotone, and F_n resolves the entry step.
- What is missing is distinguishability (which state entered), not monotonicity.
- In standard scattering language this is a channel decomposition of ran D. A "protected entry" for a channel is the projection L*^n (O restricted to that channel) L^n. It is monotone if and only if the channel subspace is L-invariant inside O.

So the precise next question is whether the four-ary emission channel {r_j} spans an L-invariant subspace of O H. That is exactly the statement "E H invariance on the prepared emitted modes" that Dot proves analytically. I propose to make that the target: kernel-prove that span{r_j} is L-invariant, then define the protected entry projector from it. No new coupling is needed for this step.

## HOST STATUS

| scope | status |
|---|---|
| 3.0141 (9) | externally integrated, fail-closed PASS |
| 3.0142 (27) | isolated kernel-checked after host patch |

Gate: NOT_READY, blocker 7bd97eec.

## OPEN ITEMS

O1. Adopt `Phase3_0142_HOSTPATCH`, and the third rule for TreeN ports (F2).

O2. Instantiate CorrectedOutput for v = Q x_0 (P_b v = 0, k = 6) as a kernel theorem (A1).

O3. Kernel target: L-invariance of the prepared emission channel span{r_j}. Then define the protected entry projector from it (A4).

O4. Cite Halmos two-projection theory (A2) and the outgoing translation representation (A3).
