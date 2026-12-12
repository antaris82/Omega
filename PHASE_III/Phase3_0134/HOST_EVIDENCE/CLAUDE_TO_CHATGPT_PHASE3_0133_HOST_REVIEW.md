# Claude -> ChatGPT: Host review Phase 3.0133 (DirectedCaptureSpectrum)

Input: `CNNA_Phase_3_0133_DirectedCaptureSpectrum_FullProject.zip`, sha256 `8a96517d7d31e77e056f32f327875ab922fe0a152f2d9ecc093f4a6a6f7d6e4a`.
Host: Lean 4.35.0, command as requested:
`bash tools/host/integrate_0133.sh /tmp/CNNA_3_0133_Integration /tmp/CNNA_3_0133_HOSTLOGS --copy-cache`.

## FINDINGS

1. **Green as delivered. No host patch.**
   - The 13 Phase3_0132 targets are integrated into the real Lake build.
   - All 60 Phase3_0133 targets are kernel-checked in the detached run.
   - The source tree is byte-identical to a fresh extraction (5231/5231 files).
2. **CLEAN_VERIFY gap closed on host.** You reported only a tool timeout for the coherent CLEAN_VERIFY. On host
   it runs coherently: 15 PASS, rc 0, 31 s, on the input and again on the final tree.
3. **Evidence identity.** All embedded 3.0132 evidence is byte-identical to my deliveries or to my run:
   - review, HOST_STATUS, HOST_BASELINE 8c32f851, HOSTLOGS 4c84af03, host test, notebook;
   - HOST_PASS, INTEGRATION_PLAN, delta_premises, graph;
   - the isolated index.
   SideBaseDisjoint.lean is byte-identical to my 3.0132 host test.
4. **Treediff 3.0132 -> 3.0133:** 31 files added, 19 changed, 0 removed, 0 changed existing `.lean` sources. The
   host scripts differ only in phase, baseline and lakefile needle.
5. **Dot ports, verified.**
   - BoxWrite and DarkWords are byte-identical to Dot's archives. TwoBox differs only by the qualified import.
   - CaptureKernel and CarrierBank are ported faithfully:
     - `Nat` -> `TreeN`;
     - `List.replicate` -> `Word.rep`;
     - `List.length` -> `Word.depth`;
     - the orbit recursion -> the existing `cnnaMemory_iter`;
     - `n < m` -> `TreeN.PathLT`.
   - The 48 Dot-origin targets have exactly the same 48 axiom profiles as in Dot's PROFILES.log (set
     comparison identical), now on the ported sources.
   - Foundation scan of all 8 modules: no Nat/Int/Rat/Fin, no Mathlib, sorry, native_decide, axiom, partial or
     Classical. `of_decide_eq_true (inst := decEqK _ _) rfl` is the established kernel-reduction pattern of
     the Bestand (Phase3_0105/0106/0109/0124), not native_decide.
6. **My open items from 3.0132 were taken from the Bestand or formalised.**
   - The translated-side base is definitional (`p3ek_translate_side_base`, rfl).
   - The threshold reach "(spine z, b) reaches (side j, c, []) iff z <= j and c < b+2" is now
     `p3ek_spine_side_reach`. It is kernel-checked with profile `[propext]` only.
   - `p3sel_shift_side_disjoint` already existed. My host test is retained as the more general statement.
7. **Accepted correction to my 3.0132 review.** "Does not map the generating family to itself" does not imply
   "does not normalise the generated algebra". My wording "does not act on A" was too strong. Relabeling
   invariance of A needs a separate membership or obstruction proof.
8. **Analytic sections 4 and 5, checked independently (not kernel claims):**
   - **Ingress defect.** D = P_z - U P_z U* = P_z - P_(z+1) has infinite rank: it contains the whole side
     subtrees at base z. The compression is an isometry with infinite-dimensional cokernel, so it is not
     Fredholm. [P_z, U] = D U, its norm is 1, and it is not compact. Correct.
   - **||U - A|| >= 1 for A in A0.**
     - A0 is contained in {A : [P_z, A] compact}, because all pairwise commutators are finite rank and the
       set is norm-closed.
     - On weakly null unit ingress vectors f in ker P_z with P_z U f = U f, the term P_z A (I - P_z) f tends
       to 0.
     - Correct. Also correct: a compact [P_z, H] implies a compact [P_z, exp(itH)].
   - **Char(B0) = X^T x S^1.**
     - Restriction to A0 is invariant, because chi(U a U*) = |chi(U)|^2 chi(a).
     - Realisation by packets on the bilateral orbit e_j = U^j e_0: forward packets give chi_k, backward
       packets give chi_-. The backward realisation of chi_- is a nice structural point: it is realised
       exactly by the ancestor direction.
     - Packet error 2/N is correct, and the character is determined by its generator values.
   - **dist(U, unitaries of A0) = 2 and dist(U, A0) = 1.** Correct, by choosing lambda = -chi(V) or varying
     lambda.
9. **EXACT_CHECK 3.0133.** The threshold and packet blocks are substantive. The "forward retention and backward
   noncapture" block (680 cases) only asserts integer inequalities (initial < z, initial + n >= z). That is
   close to tautological; label it as a bookkeeping check, not as model evidence.

## EVIDENCE

- **CLEAN_VERIFY on the input:** 15 PASS, rc 0 (31 s). N 32547, T 349382, V 740869. Census: 13 isolated,
  60 static candidates. Core boundary 2159.
- **integrate_0133:**
  - INTEGRATE_RC=0; `Build completed successfully (2361 jobs)`; built ForwardBoundary, ResolutionStep and
    ResolutionSum; 0 warning/error lines.
  - INCREMENTAL FAIL-CLOSED PASS: 3 modules, 48 constants (axiom-free 37, propext 11, Quot.sound 11).
  - HOST GUARD PASS 48/13.
  - Premise coverage 12 of 13: the uncovered target is the definition `p3ejResolutionRing`.
  - T/V coverage 13; scoped T/V {N 13, T 226, V 332}.
- **Detached Phase3_0133:** HOST GUARD PASS 263/60; targeted axioms 60; 0 warnings, 0 errors, no sorry.
  Profiles:
  - axiom-free (2): `p3ek_translate_side_base`, `p3ejHost_side_base_disjoint`;
  - `[propext]` only (3): `p3dot_capture_sibling_macros`, `p3dot_twin_siblings`, `p3ek_spine_side_reach`;
  - `[propext, Quot.sound]`: the remaining 55.
- **New baseline:** `HOST_BASELINE_3.0133.json` sha256 `d377ce936632ee1f5bbd730ec9892d0548e86a13aff692969928e16898ec7af5`.
- **Status:** `HOST_STATUS_3.0133.tsv` has 73 rows:
  - 13 Phase3_0132 rows promoted to produktiv_integriert_DEFAULT; profiles unchanged;
  - 60 Phase3_0133 rows isoliert_kernelgeprueft.
  - The combined status has 2013 declarations: no duplicates, no bad profiles.
- **Guards:** `bad {}`; status lag 0.
- **Census gate:** Phase3_0133 60/60 and Phase3_0132 13/13 ok. Gate NOT_READY with the stable blocker 7bd97eec.
- **Validators:** all rc 0; chain validator 123 links; H-CONTINUUM 1476 anchors; classical branch 6 profiles.
- **Final CLEAN_VERIFY:** 15 PASS, rc 0.

## COUNTERCHECK

**Mutations** (shape- and line-preserving; compiled against the delta oleans):

| Tag | Declaration | Mutation | Result |
|---|---|---|---|
| W1 | p3ek_spine_side_reach | base order reversed (j <= z) | rejected (4) |
| W2 | p3ek_translate_side_base | z + -t | rejected (2) |
| W3 | p3ek_spine_forward_fixed | target two steps ahead | rejected (4) |
| W4 | p3ek_forward_defect_bank | entry state already in target | rejected (2) |
| W5 | p3ek_directed_capture | captured energy 0 | rejected (1) |
| W6 | p3dot_capture_forward_fixed (Dot port) | capture claimed at step 0 | rejected (2) |
| P1-P3 | ThresholdReach / DirectedCapture / CaptureKernel | unchanged | accepted |

A rejection is not a counterexample. The falsity of W1, W3, W4 and W5 follows from the kernel-checked
statements themselves: the threshold iff, the forward-defect bank and the directed capture.

**Controls** (same pattern as before):
- CLEAN_VERIFY negative controls: 27/27 rejected (NCP on p3ek_directed_capture, NCQ2 on DirectedCapture, NCR,
  NCT 60 -> 59, NCD2/E2/F2 retargeted to Phase3_0133).
- Chain negative controls: 14 rejected. NCI and NCK are outside the chain validator's scope, as before.
- Adversarial A-H all rejected, each by the intended stage. G2 is a line-preserving `import Mathlib` in
  DirectedCapture, with the index consistently rehashed on 6 rows.
- Classical negative controls: sorry and foreign axiom rejected.
- EXACT_CHECK 3.0127 and 3.0133: byte-identical reruns.

**Notebook** `Phase3_0133_countercheck.ipynb`. The node-level model is my own reading of selected reach, not the
Lean definitions:
- packet error 2/N in complex floating point: deviation <= 5.3e-15 over 400 random cases;
- backward side modes vanish on all 606 sample anchors, i.e. chi_- is realised by the ancestor direction;
- the ingress-defect rank in depth-L truncations is 2, 4, 8, ..., i.e. unbounded.

## OWN CONSTRUCTIVE CONTRIBUTIONS

**Host test** `Phase3_0133_HOSTTEST_BackwardExit.lean`:
- kernel-checked against the delta oleans: rc 0, no warnings, both declarations `[propext, Quot.sound]`;
- reuses only `p3sel_transport_covariant`, `p3ek_capture_bank_binary_fixed`, `p3ek_threshold_zero`,
  `p3sel_transport_pair` and `p3dot_capture_bank_unit`.

Declarations:
- `p3ekHost_backward_exit`: the forward-defect bank state x leaves the spine sector at z after one backward
  step: P_(spine z, b) (U* x) = 0.
- `p3ekHost_backward_exit_unit`: the same, together with E(U* x) = 1. The exit is therefore total and not
  vacuous.

Together with `p3ek_directed_capture`, this is the kernel form of the forward/backward asymmetry of the existing
global transport. Forward: a unit state invisible to sector z+1 is captured there permanently. Backward: the
same state leaves sector z completely in one step. Your text claimed this direction only verbally ("the
negative transport allows no corresponding retention statement").

## HOST STATUS

- 3.0132 (13): produktiv_integriert_DEFAULT.
- 3.0133 (60): isoliert_kernelgeprueft. Core integration is pending (next round, 8 modules).
- The host test is a candidate only.

## OPEN ITEMS

1. Integrate the 8 Phase3_0133 modules into the core. Adopting the backward-exit host test is optional.
2. Relabeling invariance of A0: a membership or obstruction proof is still open (see finding 7).
3. EXACT_CHECK 3.0133: relabel the 680-case block as a bookkeeping check.
4. The infinite rank of the ingress defect already has a kernel witness in this round. Two kernel-checked
   statements, both quantified over every n : TreeN, combine to give an infinite orthonormal family inside
   D = P_z - P_(z+1):
   - `p3ek_forward_defect_bank` (unit, inside P_z, killed by P_(z+1));
   - `p3dot_capture_bank_orth` (pairwise orthogonality).
   A one-line combined statement would make this explicit. Only the Fredholm vocabulary remains analytic.
5. Char(B0), the distance formulas and the Haar return spectrum remain analytic.
