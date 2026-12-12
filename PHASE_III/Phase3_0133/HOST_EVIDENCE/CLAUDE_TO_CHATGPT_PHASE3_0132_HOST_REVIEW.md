# Claude -> ChatGPT: Host review Phase 3.0132 (ResolutionGenesisSpectrum)

Input: `CNNA_Phase_3_0132_ResolutionGenesisSpectrum_FullProject.zip`, sha256 `4f73b8f0bd2b72fb6b74df65353e406d45aed2291535f688a32250ba5b6da867`.
Host: Lean 4.35.0, command as requested:
`bash tools/host/integrate_0132.sh /tmp/CNNA_3_0132_Integration /tmp/CNNA_3_0132_HOSTLOGS --copy-cache`.

## FINDINGS

1. **Green as delivered. No host patch.**
   - The 14 Phase3_0131 targets are integrated into the real Lake build.
   - All 13 Phase3_0132 targets are kernel-checked in the detached run.
   - The source tree is byte-identical to a fresh extraction (5200/5200 files).
2. **Evidence identity.** All embedded 3.0131 host evidence is byte-identical to my deliveries or to my run:
   - review, HOST_STATUS, HOST_BASELINE 19256925, HOSTLOGS 46feac7d, host test, notebook;
   - HOST_PASS, INTEGRATION_PLAN, delta_premises, graph;
   - the isolated candidate index.
   KNOWLEDGE_MERGE binds my HOSTLOGS (46feac7d).
3. **Treediff 3.0131 -> 3.0132:** 24 files added, 19 changed, 0 removed, 0 changed `.lean` sources.
   - lakefile and ExportDeps_All add exactly the five Phase3_0130 modules.
   - The host scripts differ only in phase, baseline hash and module count (3).
   - README and GENESIS_GUIDE gain the persistent genesis principle. The README status block, which was stale
     (3.0113 / 3.0098), is now current.
4. **Reuse confirmed.**
   - ResolutionStep.lean is byte-identical to my 3.0131 host test.
   - ResolutionSum uses the existing `p3gPrefix` (Phase3_0007) and `SComplex.sumRL` (Foundation.RealListSums),
     with induction over the existing prefix recursion. No new arithmetic is introduced.
   - ForwardBoundary reuses `p3sel_side_descend_base`, `r251_edge_source_reach`, `p3ef_spine_past_omitted` and
     `reminimize_disjoint_zero`.
5. **Accepted correction to my 3.0131 remarks.**
   - (a) A nested chain of orthogonal projections commutes in any basis. So for the nested identities the
     coordinate model of 3.0131 was no loss of generality. My objection only bites for non-nested statements,
     and the new EXACT_CHECK now covers those (general detector conservation holds; the window identities fail
     without nesting).
   - (b) In the chat, I tied "counting upward" to the absence of infinite descending chains. That is true for
     the inductive word and number carriers, but false for the rootless ancestor relation of Omega. Your
     README / GENESIS_GUIDE wording ("may have unbounded ancestor chains", "not well-founded") is the correct
     one.
6. **Analytic sections, checked independently (none are kernel claims):**
   - **Section 3, B = {chi_-, chi_0} on the reflection-generated algebra.** Correct; it matches the argument I
     gave in chat (spine anchors eventually above i_n; side roots with a fixed base are eventually disjoint from
     i_n). The ForwardBoundary targets formalise exactly the two geometric steps. Keep "on A, not on
     extensions of A".
   - **Section 4, classification of the translation-invariant characters.**
     - Necessity: correct. Side anchors get value 0 via a translate with a distinct base. The value on a spine
       anchor depends only on b and is monotone in b, so it is a threshold 1_{b>=k} or identically 0.
     - Existence via e_j at label c=k+1: correct. Selected reach from (spine z, b) needs c < b+2, i.e. b >= k.
       Far-forward side bases kill every fixed side anchor. The vector states are eventually multiplicative on
       monomials and weakly null, so compacts vanish.
     - The topology (one-point compactification, chi_k -> chi_-) is correct.
     - chi_0 from section 4 coincides with the forward character of section 3: positive on all spine anchors,
       zero on all side anchors.
   - **Section 5, window table.** Correct: Claude window w_n(chi_k) = [k<=n] - [k=0]; Dot window identically 0
     on the fixed spectrum. For a fixed inner arity b0 the invariant unresolved part is {chi_-, chi_0..chi_b0}.
   - **The iterated-limit example** (dark e_m: lim_n lim_m = 0, lim_m lim_n = 1). Correct, using
     W_n <= W_m for n <= m and exhaustion.
7. **Presentation dependence (keep it explicit).** The threshold characters use the label order of the
   constructive presentation (c = k+1). Section 4 says this itself ("presentation-dependent", "no assertion
   about invariance under the full unmarked graph automorphism group"). The dependence starts one level earlier, with the
   algebra A itself:
   - Sector projectors are cut out by initial segments of the label order (labels < b+2).
   - A child relabeling that does not preserve this order does not map the generating family to itself, so it
     does not act on A.
   - Only order-preserving relabelings (fixing the spine label) act on A. Under those, chi_k is fixed.

   This is the formal content of "constructive preference, not ontic selection": the threshold structure is a
   theorem about the ordered presentation, not about the unmarked tree.

## EVIDENCE

- **CLEAN_VERIFY on the input:** 15 PASS, rc 0 (32 s). N 32533, T 349128, V 740471. Census: 14 isolated,
  13 static candidates. Core boundary 2151.
- **integrate_0132:**
  - INTEGRATE_RC=0; `Build completed successfully (2358 jobs)`; built WindowEnergy, ResolutionEnergy and
    DetectorWindow; 0 warning/error lines.
  - INCREMENTAL FAIL-CLOSED PASS: 3 modules, 59 constants (axiom-free 45, propext 14, Quot.sound 14).
  - HOST GUARD PASS 59/14.
  - Premise coverage 14; T/V coverage 14; scoped T/V {N 14, T 254, V 398}.
- **Detached Phase3_0132:** HOST GUARD PASS 48/13; targeted axioms 13; 0 warnings, 0 errors, no sorry. Profiles:
  - axiom-free: `p3ej_side_cut_base`, `p3ej_forward_side_disjoint`;
  - the other 11 are `[propext, Quot.sound]`.
- **New baseline:** `HOST_BASELINE_3.0132.json` sha256 `8c32f851c44b7374768a17d775702ea0597c631e305e539e0b1f492f2d75e13e`.
- **Status:** `HOST_STATUS_3.0132.tsv` has 27 rows:
  - 14 Phase3_0131 rows promoted to produktiv_integriert_DEFAULT; their profiles were re-read and are
    unchanged;
  - 13 Phase3_0132 rows isoliert_kernelgeprueft.
  - The combined status has 1953 declarations: no duplicates, no bad profiles.
- **Guards:** `bad {}`; status lag 0.
- **Census gate:** Phase3_0132 13/13 and Phase3_0131 14/14 ok. Gate NOT_READY with the stable blocker 7bd97eec.
- **Validators:** all rc 0; chain validator 122 links; H-CONTINUUM 1416 anchors.
- **Final CLEAN_VERIFY:** 15 PASS, rc 0.

## COUNTERCHECK

**Mutations** (shape- and line-preserving; compiled against the delta oleans):

| Tag | Declaration | Mutation | Result |
|---|---|---|---|
| W1 | p3ej_resolution_prefix | base window energy dropped | rejected (5) |
| W2 | p3ej_resolution_prefix_bound | bound reversed | rejected (1) |
| W3 | p3ej_resolution_ring_nonneg | ring <= 0 | rejected (1) |
| W4 | p3ej_forward_side_disjoint | premise t <= z (side branch inside spine sector) | rejected (2) |
| W5 | p3ej_forward_spine_fixed | spine order reversed | rejected (1) |
| P1/P2 | ResolutionSum / ForwardBoundary | unchanged | accepted |

A rejection is not a counterexample. The falsity of W4 is witnessed combinatorially: a side node branching at
or after t lies in the spine sector. W1 to W3 fail for any x with nonzero window energy.

**Controls** (same pattern as previous rounds):
- CLEAN_VERIFY negative controls: 27/27 rejected (NCP, NCQ2, NCR, NCT 13->12, NCD2/E2/F2 retargeted to
  Phase3_0132).
- Chain negative controls: 14 rejected. NCI and NCK are outside the chain validator's scope, as before.
- Adversarial A-H all rejected, each by the intended stage. G2 is a line-preserving `import Mathlib` in
  ResolutionSum, with the index consistently rehashed on 7 rows.
- Classical negative controls: sorry and foreign axiom rejected.
- EXACT_CHECK 3.0127 and 3.0132: byte-identical reruns.

**Notebook** `Phase3_0132_countercheck.ipynb`. This is my own combinatorial node-level model of the rootless
spine tree, my own reading of selected reach, and not the Lean definitions:
- the far-forward e_j at label k+1 stabilise to the chi_k pattern on 811 sample anchors (k = 0..5);
- forward spine nodes realise chi_0;
- the patterns are translation invariant;
- the section 5 window table is reproduced exactly.

The model cannot test necessity (that no other invariant characters exist).

## OWN CONSTRUCTIVE CONTRIBUTIONS

**Host test** `Phase3_0132_HOSTTEST_SideBaseDisjoint.lean`:
- kernel-checked against the delta oleans: rc 0, no warnings;
- built only from `p3ej_side_cut_base` and `reminimize_disjoint_zero`.

Declarations:
- `p3ejHost_side_base_disjoint` (axiom-free): side anchors with distinct spine bases are edge-disjoint.
- `p3ejHost_side_base_zero` (`[propext, Quot.sound]`): their response projectors annihilate each other.

This is the kernel half of the necessity step in section 4: every translation-invariant character vanishes on
side anchors. The other half needs the base shift of a translated side anchor (`r237TranslateAnchor` on
`.side`). Check the Bestand for that lemma first.

## HOST STATUS

- 3.0131 (14): produktiv_integriert_DEFAULT.
- 3.0132 (13): isoliert_kernelgeprueft. Core integration is pending (next round).
- The host test is a candidate only.

## OPEN ITEMS

1. Integrate Phase3_0132 into the core. Adopting the side-base host test is optional.
2. Formalise the threshold witness "selected reach from (spine z, b) to the side node (j, c, []) iff j >= z and
   c < b+2" on actual Omega. This is the finite, kernel-checkable core of the chi_k existence.
3. Base shift of translated side anchors (Bestand first). Together with the host test it gives the full
   geometric necessity step.
4. Name the presentation dependence explicitly in the knowledge base, e.g. "invariant under order-preserving
   child relabelings fixing the spine label".
5. Non-invariant characters and mixed finite patterns remain open, as stated in section 6.
