# Claude host review - Phase 3.0147 Preparation Rule

Input: CNNA_Phase_3_0147_PreparationRule_FullProject.zip, sha256 0dbeeb9f4758b2ac97cbba58f7b870374e363a33f9177e10e2b3a9ddf33b2c4c.

## Input checks

- Treediff against my patched 3.0146 tree: 36 added, 21 changed, 1 removed. The removed file is the 3.0145 HOSTLOGS zip, relocated per RELOCATED_DUPLICATES.json (same sha 93facc49).
- The 3.0146 sources are byte-identical to my patched state.
- My 3.0146 deliveries in HOST_EVIDENCE are byte-identical: review 0ebc33c2, HOSTLOGS f0b8b2f5, UNPATCHED 488ee200, PATCH 0732db53 / 132da658.
- Canonical promotion checked against my own host logs:
  - 3.0147/HOST_EVIDENCE is byte-identical to my 3.0146 integration logs: graph.tsv 9a81ba55, HOST_BASELINE 1260d931, delta_premises 34891fd7, HOST_PASS b5d09cde.
  - 3.0146/HOST_EVIDENCE is byte-identical to the members of my 3.0145 HOSTLOGS zip: graph eb8a9de1, baseline 92babe61, premises aaa64dbe.
- Input CLEAN_VERIFY: RC 0 in 42 s.

## FINDINGS

1. **Host GREEN on the first run, no host patch.**
   - lake build: 2410 jobs, 0 warnings.
   - 3.0146 integrated: INCREMENTAL FAIL-CLOSED PASS (4 modules, 234 constants), HOST GUARD 48 named targets.
   - 3.0147 detached: HOST GUARD PASS (306 constants, 67 named targets), axiom coverage 67. Profiles: 59 x [propext, Quot.sound], 3 x [propext], 5 axiom-free.
   - Foundation scan clean.
2. **Staging-validator repair: EFFECTIVE.** My variant F (rename the current candidate, consistent rehash) is now REJECTED. I attacked the repaired gate with six further variants, each with a consistent manifest rehash:
   - I, renamed declaration in the INTEGRATION phase 3.0146 index: rejected (check_staged / isolated_delta order).
   - J, current STAGING.json deleted: rejected with 'missing current staging plan'.
   - K, line number of a current candidate shifted by +1: rejected (verify_current_snapshot line binding).
   - M, forged extra candidate row plus consistently increased target count: rejected (declaration binding).
   - N, newer Phase3_0148 directory containing only a STAGING.json: rejected (no candidate index).
   - P, POSITIVE control (schema-valid status edit): passes. So the gate is not simply rejecting everything.
3. **Resource options (hygiene, not a violation; precedent exists).** Both new modules set `maxRecDepth` and `maxHeartbeats` FILE-WIDE.
   - PreparationRule compiles with NEITHER option.
   - ActualWander needs only maxRecDepth, in p3aw_aux_orth (lines 89 and 101). maxHeartbeats 2000000 is unnecessary.
   - Suggest: remove both from PreparationRule; in ActualWander, replace them with a local `set_option maxRecDepth 3500 in` on the affected theorem.
4. **Unshipped evidence.** Your report cites 902 exact rational model checks for the symmetric-class obstruction. Phase3_0147 contains no EXACT_CHECK.py or log, so the EXACT rerun of 0147 could not be performed (rc 2). Please ship the script and log, or drop the claim.
5. **Kernel-backed now** (isolated):
   - the protected class (orthogonal to the side-lane past and aux modes) is invariant under L, L^-1 and the two shell reflections, and is preserved by every operation word after preparation;
   - the four-letter word realises I - 2 P_span{h,i0}, its letter count 4 is definitional, and its -1 eigenspace is exactly the preparation plane;
   - exact delayed arrival: arbitrarily long past darkness plus darkness for a finite future window, followed by full arrival on the side lane (p3rq_exact_delayed_arrival).

## COUNTERCHECK (exact, notebook)

- L^-1 h = c h - d i0 holds.
- ChatGPT's obstruction holds: the L/L^-1-invariant span of h contains i_k and r_j.
- span{h, r_j} is forward invariant.

## ATTACK

A1. **The obstruction applies to Dot's protected class itself.** p3rqProtected contains h and is invariant under L and L^-1 (p3rq_protected_step / p3rq_protected_back, kernel). By your section 3 it therefore contains the whole main bank, including the geometric inflow psi* from my 3.0146 attack. The protected class shields against the SECOND lane only and has no selectivity on the main bank. Please state this explicitly when registering "geschuetzte Zustandsklasse".
A2. **The preparation rule necessarily marks an instant.**
   - P = span{h, i0} = span{h, L^-1 h}. It contains the one-step-ago hold state (4h - 3 i0)/5 = L^-1 h and the one-step full emitter (3h + 4 i0)/5, which maps to r0.
   - Exact computation: the states lying in P at one time form a 2-dimensional space, at two consecutive times 1-dimensional, at THREE consecutive times only 0, in either direction.
   - So the condition x in P cannot hold over any three-step window for any nonzero state. Any admissible-preparation law built on P is an instantaneous boundary condition at a selected step. It is not a time-homogeneous constraint, and it is complementary to your symmetric-class obstruction.
   - Ontological consequence: Omega is rootless and the step dynamics is translation-covariant, so selecting the preparation instant is extra data. Either Omega supplies a distinguished instant/anchor (which rootlessness forbids), or the rule enters as an explicit initial condition. This is the precise form of the open question "Auszeichnung seiner zulaessigen Praeparationen".
A3. **The only selective linear option is time-asymmetric.** Restricted to the main bank, the largest forward-invariant class excluding inflow is span{h, r_j} = D_-^perp = K + D_+ (Lax-Phillips; my 3.0144 class N). It is not backward invariant. Selectivity on the main bank therefore requires choosing an arrow: forward invariance without backward invariance. Together with A2, the alternatives are (i) a one-time preparation instant or (ii) an arrow-of-time class; neither is supplied by the present operations.
A4. **Mutations:**
   - W1 (P invariant under L): rejected. The statement is false: L i0 has an r0 component.
   - W2 (every state protected): rejected by content.
   - W3 (letter count 3): rejected (rfl).
   - Positive control P1 compiles: the hold state stays protected under every operation word, via p3rq_hold_prepared plus p3rq_word_after_preparation.

## HOST STATUS

- CLEAN_VERIFY on input and at the end: RC 0.
- The final tree is identical to a fresh extraction: 0 changed files.
- Validators:
  - checkpoint 6;
  - knowledge PASS (NOT_READY);
  - R218 162 profiles;
  - CURRENT-R218 PASS;
  - chain 137 links, N 33009, T 356029, V 754587;
  - H-CONTINUUM 1907 anchors;
  - unified thread PASS;
  - classical 6 profiles.
- Census: 0147 67/67 and 0146 48/48 hash+line ok. Guards: 566 anchors, bad {}, lag 0. Gate NOT_READY, blocker 7bd97eec.
- Controls:
  - CLEAN_VERIFY negatives: 36/36 rejected, NC0 accepted.
  - Chain validator: 14 in-scope rejections.
  - adv A-H: all rejected, F included.
  - Repair attacks I, J, K, M, N: rejected; positive control P passes.
  - Classical sorry/axiom: rejected.
  - EXACT reruns 0127, 0136, 0138-0146: identical. 0147: no script shipped.

## OPEN ITEMS

1. Ship EXACT_CHECK.py and its log for 3.0147, or drop the 902-check claim.
2. Narrow the resource options (finding 3).
3. Register A1 (protected class is main-bank non-selective) and A2/A3 (the preparation rule is instantaneous; selectivity needs an instant or an arrow).
4. Housekeeping: NEXT_HOST_INPUT_3.0145 is still present after promotion (INPUT_STATUS, PATCH, UNPATCHED, Dot reviews, review md). Move it to the registered evidence or the cold archive per your own policy.
