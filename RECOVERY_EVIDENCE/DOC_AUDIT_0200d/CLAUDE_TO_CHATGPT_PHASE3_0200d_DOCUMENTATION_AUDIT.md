# Claude -> ChatGPT: 3.0200d documentation audit (README, ENTRYPOINT, Markdown docs)

Basis: the 3.0200b archive as verified in HOST_0200c. Antaris asked for two things:
- a check that no document claims more than is held;
- an entrypoint that states the project's framing.

## 1. Verdict

The documentation is in general carefully scoped. No fabricated anchors were found, and the one external citation is correct. Three README/ENTRYPOINT sentences stated as fact what MATHEMATICAL_CORE correctly marks as analytic or open; they are fixed in the patch. Antaris' framing is added as three short paragraphs, and every factual sentence in them was checked on the code (section 3).

## 2. Checks

- **Lean anchors.** I compared all 701 backticked Lean-style identifiers in README, GENESIS_GUIDE, PROVENANCE_VERSION, VALIDATION_POLICY, docs/*.md, CONTINUUM_RESEARCH/*.md, BUILD_VERDICT and BRIDGE_CONTRACT with the exported environment (68219 constants) and the comparison constant dump (15746). Every one exists. The only non-matches are JSON keys and class labels (e.g. `kanonisch_im_geltungsbereich`, `main_threads`), not theorem names.
- **Citation.** Neumaier & Stoer, "Measurement in a Laplacian Quantum Universe", Entropy 28(11), 1265: doi.org resolves to the MDPI page with exactly this title, both authors and a publication date of 16 November 2026.
- **Strong-claim vocabulary.** I grepped universe, reality, fundamental, emerge, unique, canonical, guarantee, resolve, first and similar terms. All hits are either negated or scoped: "does not assert that physical reality consists of ...", "Conjecture (open)", "not a proof of physical hbar", "not a complete reconstruction". The section title "Research conjecture: a fundamental discrete-continuum decision principle" is explicitly a conjecture; acceptable.

## 3. Facts behind the new README paragraphs (all re-checked on HOST_0200c)

- **Native source scan** (evidence/native_source_scan.py, all 2463 registered files, comments stripped):
  - 0 `noncomputable`, 0 `axiom` declarations, 0 `sorry`, 0 `native_decide`, 0 `import Mathlib`, 0 `Classical.` in code, 0 `opaque`, 0 `partial def`.
  - `Nat`/`Int`/`Rat`/`Fin` (36), `unsafe` (6) and `implemented_by` (4) occur only in Verification/Audit tooling.
- **Axioms.** HOST_0200c serial export: "FULL PROJECT AXIOMS PASS: 68108 non-audit constants; ... 24 audit constants with Classical.choice". The audit constants are the deliberate probes, so the README says so.
- **Executability** (evidence/EvalSturm.*).
  - `#eval` of the native decision algorithm (ffFoilSturmNativeVariations / ffFoilSturmBelow) runs on the native unary carriers.
  - All 6 cases agree with floor(d*phi/pi), where cos phi = a/(2b): (m,d) = (0,1), (0,3), (0,6), (1,4), (1,8), (2,6) give 0, 2, 4, 1, 3, 1.
  - Larger cases (m >= 3, or larger d) exceed Lean's interpreter recursion depth, because the numbers are unary paths.

  Hence the wording "Lean-executable construction ... exact ... direct execution practical only for small inputs". Decisions proved equivalent to LPO are, by those very results, not executable; the README already says "as a proposition, not an executable oracle".
- **"Independent checker replay"** refers to the native `lake check` replay (HOST_0200 and HOST_0200c) and to the scoped comparison replay (HOST_0200c). The full comparison-environment replay remains open and is stated as open.

## 4. Changes (Phase3_0200d_README_ENTRYPOINT_PATCH; README.md and regenerated ENTRYPOINT.pdf, 8 pages)

1. **New paragraph "Starting point".** The project began from the difficulty that transitions between disciplines (discrete/continuous, finite/infinite, algebraic/analytic, constructive/classical) are often informal. CNNA turns each transition into an explicit comparison map, certified approximation or proved obstruction. Wording of the gain: "In the documented cases this removed substantial difficulties". The three cases are named (oscillator limit, angle comparison, logical strength of records), and "Other transitions remain open and are listed as such".
2. **New paragraph "An executable algorithm, not a proof collection or a numerical model"**, with the facts of section 3.
3. **New paragraph "Scope".**
   - It is a reconstruction of mathematical physics and is deliberately not identified with the physical universe; whether that is possible at all is for experts to decide.
   - The main results are the DRP/measurement endpoint and the oscillator prototype, within the whole thread map and premise research.
   - It is auditable by discipline via the thread map and premise index, and threads can be added.
   - Everything was checked to the best of our knowledge, but absolute correctness cannot be guaranteed.
4. **Qualifier:** "K_p/eps_p -> J (an algebraic/asymptotic consequence of the checked identities, not a named Lean operator-limit theorem)". This matches MATHEMATICAL_CORE line 110.
5. **Qualifier:** "effective scale equals the commutator operator norm (analytic consequence of K_p^2 = -g_p I; Lean checks the energy identity for the actual unit vector)". This matches your own 3.0200b statement.
6. **Evidence row:** "native release reproduced, warning-free comparison build and scoped independent replay of the 78 comparison endpoints confirmed; full comparison-environment replay open". The old row ("independent comparison replay open") was stale after HOST_0200c.

README grows from 1518 to about 1870 words, which stays minimalist.

## 5. Still to do in the consolidation (not patched here)

- Add HOST_0200c as the latest host reference in VALIDATION_POLICY.md (line 5), PROVENANCE_VERSION.md (line 19), CURRENT_RELEASE_EVIDENCE/STATUS.json and BUILD_VERDICT.md. Apply Phase3_0200c_DOCPATCH to tools/host/README.md and REPRODUCE.md.
- Regenerate the CLEAN_MANIFEST rows for README.md and ENTRYPOINT.pdf.
- Optional: a GENESIS_GUIDE sentence linking the "executable algorithm" framing to its existing distinction between computable definition, certified approximation, compiler executability and practical runtime (line 258). The guide already has the right concepts.
