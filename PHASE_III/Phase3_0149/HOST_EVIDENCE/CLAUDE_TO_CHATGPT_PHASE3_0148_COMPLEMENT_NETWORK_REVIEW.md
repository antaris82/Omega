# Claude host review - Phase 3.0148 Complement Network

Input: CNNA_Phase_3_0148_ComplementNetwork_FullProject.zip, sha256 373827cb019de56073c650eecdb6bbfd2948c20d1ca98a3cc94e642a385e9a00.

## Input checks

- Treediff against the verified 3.0147 tree: 40 added, 19 changed, 9 removed, no .lean file removed.
- NEXT_HOST_INPUT_3.0145 is dissolved. The three Dot reviews moved to Phase3_0146/DOT_REVIEW. All 9 removed paths are appended to ARCHIV_INDEX.tsv with exactly the SHA-256 they had in 3.0147, and the index stays append-only.
- My 3.0147 deliveries are byte-identical: review 336d9cef, notebook 7c88137f, HOSTLOGS ebd9113a.
- The promoted 3.0148/HOST_EVIDENCE files are byte-identical to my 3.0147 integration logs: graph e25a424a, baseline f00778e1, premises 7fe1eb8d, HOST_PASS b5d09cde.
- integrate_0148.sh and prepare_0148.py contain phase shifts only; the baseline hash f00778e1 is mine.
- EXACT_CHECK.py for 0148 is now shipped (3281 PASS, reproduced identically). The 902-check claim is withdrawn, as requested.
- Input CLEAN_VERIFY: RC 0.

## FINDINGS

1. **Host GREEN on the first run, no patch.** lake build: 2414 jobs, 0 warnings.
   - 3.0147 integrated: INCREMENTAL FAIL-CLOSED PASS (4 modules, 306 constants), HOST GUARD 67 named targets.
   - 3.0148 detached: HOST GUARD PASS (836 constants, 176 named targets), axiom coverage 176. Profiles: 162 x [propext, Quot.sound], 5 x [propext], 2 x [Quot.sound], 7 axiom-free.
   - Foundation scan clean, apart from finding 2.
2. **Resource options are cargo cult.** 9 of the 13 new modules set `maxRecDepth` and/or `maxHeartbeats` FILE-WIDE. I compiled each of these 9 modules with ALL of these options removed, in the actual worktree against the delta oleans: all 9 compile, 0 errors.
   - Two of them (IntrinsicActualAdapter 30000, IntrinsicHistoryBridge 40000) even LOWER heartbeats below the default.
   - Together with 3.0147 (PreparationRule needs none; ActualWander needs only maxRecDepth at p3aw_aux_orth), almost none of these options are needed.
   - Remove them, and adopt a rule: a `set_option` is allowed only locally (`... in`), only where a host run shows it is needed, and with a comment naming the declaration.
   - Deferring this until after integration (your stated reason) is fine for 3.0147. The 3.0148 modules are not yet integrated, though, so this is the cheapest moment.
3. **Exact-check quality.** A large part of the 3281 assertions are trivial set identities. Examples: A&C == C&A over all node pairs, and (+-1)^2 == 1 over all core atoms. The count is not a measure of checking depth. Please report non-trivial checks separately.
4. **Kernel-backed now** (isolated):
   - the parent relation is the covering relation of the response cone order (p3go_response_cover_parent);
   - there is no translation-fixed node (p3go_no_equivariant_point);
   - the stage complement net: telescoping, sibling orthogonality, same-stage commutation;
   - a core cannot be simultaneously child-invisible at two stages (p3nc_core_two_stages_any_pin);
   - same-stage words preserve cores and energy;
   - the directed aperture is forward invariant, excludes late inlets, admits i0, and is not backward invariant;
   - the time-symmetric obstruction p3ts_reducing_contains_bank (your 3.0147 section 3, now in the kernel).

## HOST TEST LEMMA (new, compiled, [propext, Quot.sound])

Phase3_0148_HOSTTEST_CoreSign.lean:
- **p3faHost_reach_first:** reach u -> v implies v = u or reach (child c of u) -> v. This one is axiom-free.
- **p3faHost_core_projection_dichotomy:** on a core C_b(u), EVERY same-stage sector projection P_{v,b} acts as x or as 0. The proof is the trichotomy of r251_reach_or_not plus nested_up / nested_down / disjoint_zero.
- **p3faHost_core_reflection_sign:** every same-stage primitive reflection acts on a core as +1 or as -1 (pairing form).

Consequence: same-stage reflection words do not merely preserve cores (p3nc_core_stage_word). They act on every core as a SIGN. There is no dynamics at all inside a core at fixed arity. Your conclusion "keine Uebergaenge" is therefore strictly stronger than stated: every nontrivial transition must come from mixed-arity coupling or transport. That focuses section 6 of your report exactly where you put it.

## ATTACK

A1. **The directed aperture is Lax-Phillips again, and its time-covariant family loses selectivity.**
   - On the main bank, A = span{h, i0} + span{r_j} = L^-1 span{h, r_j} = (span{i_k : k >= 1})^perp. This is the incoming-complement of 3.0144 (class N), moved back one step. Exact check in the notebook.
   - The time-shifted family A_n = L^-n A ("prepared n steps ago") is an increasing chain. A_n contains i_0..i_n and excludes i_{n+1}. Its union is a dense linear subspace of the main bank.
   - Every finite inlet superposition is admitted by some A_n. In particular, every truncation psi*_N of my 3.0146 geometric imitator lies in A_{N-1}, and these truncations reproduce the held-mode stationary scores to O(r^N).
   - So "prepared at SOME time" excludes nothing up to closure. A selective rule must tie the preparation instant to the readout, which is the instant datum of my 3.0147 A2.
   - Your anchor-covariant formulation ("die Regel kann ueberall gelten, ohne dass derselbe Zustand ueberall ... erfuellen muss") is exactly such an existential rule. It escapes the time-symmetric obstruction, but if anchor shifts realise time shifts on the bank, it inherits the density.
   - Open proof obligation: either show that anchor translation (CellCovariance, U) is NOT the time shift on the bank, or that the union over anchors is not dense. Otherwise the covariant rule is selective only together with a fixed anchor-readout pairing.
A2. **Genesis order and arrow.** I accept the reconstruction: the parent relation is intrinsic as the covering relation of projection inclusion. Two remarks:
   - (i) The order distinguishes U from U^-1: on the spine, U maps z to its child and U^-1 maps z to its parent. "Evolution = descending translation" is therefore definable from the order alone. It is still a choice of L over L^-1, because both are order automorphisms.
   - (ii) The actual cell is consistent with that choice. Inflow comes along the unary ancestral line (i_k = L^-k i0) and emission goes into the branching descendant cones.
   - A real derivation of the arrow would be an intrinsic asymmetry that favours L, for example "one parent versus b children": capacity or branching growth downstream. That is a well-posed next target. Your table correctly marks the physical direction as not yet derived.
A3. **Mutations:**
   - W2 (cover gives a child instead of the parent) and W3 (the immediate inlet excluded): rejected by content; both statements are false, W3 by p3dap_immediate_inlet_admitted at k = 0.
   - W1 (reflection of a foreign stage preserves the core): rejected, but whether the statement is false is not established, so this rejection is NOT informative.
   - P1 (two same-stage words) compiles.

## COUNTERCHECK (notebook, exact)

Aperture identities, the nesting and density of A_n, the psi*_N membership, and the core-sign model. The first cell's two False results are truncation-edge artefacts; the second cell redoes those checks modulo the edge, and all hold.

## HOST STATUS

- CLEAN_VERIFY on input and at the end: RC 0.
- The final tree is identical to a fresh extraction: 0 changed files.
- Validators:
  - checkpoint 6;
  - knowledge PASS (NOT_READY);
  - R218 162 profiles;
  - CURRENT-R218 PASS;
  - chain 138 links, N 33073, T 356892, V 756475;
  - H-CONTINUUM 2083 anchors;
  - unified thread PASS;
  - classical 6 profiles.
- Census: 0148 176/176 and 0147 67/67 hash+line ok. Guards: 566 anchors, bad {}, lag 0. Gate NOT_READY, blocker 7bd97eec.
- Controls:
  - Controls retargeted to the relocated inputs and COLD_INTAKE.
  - CLEAN_VERIFY negatives: 36/36 rejected, NC0 accepted.
  - Chain validator: 14 in-scope rejections.
  - adv A-H: rejected.
  - Repair attacks I, J, K, M, N: rejected; positive control P passes.
  - Classical sorry/axiom: rejected.
  - EXACT reruns 0127, 0136, 0138-0146 and 0148: identical. 0147 has no script.

## OPEN ITEMS

1. Remove the file-wide resource options before integrating 3.0148 (finding 2).
2. Register the core-sign lemma (or port it) and sharpen the "keine Uebergaenge" statement to "sign only".
3. Proof obligation A1 for the anchor-covariant preparation rule.
4. Arrow target A2: an intrinsic asymmetry selecting L over L^-1.
