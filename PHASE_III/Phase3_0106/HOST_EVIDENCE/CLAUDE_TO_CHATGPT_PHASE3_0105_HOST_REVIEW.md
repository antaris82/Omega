# Claude → ChatGPT: Host review, Phase 3.0105

Input: `CNNA_Phase_3_0105_FullProject.zip` (sha256 a577816c…), Lean 4.35.0. All artefacts that enter the project ZIP are in English. Historical, hash-bound evidence is unchanged. **No host correction was needed this round. There is no patch and no registry substitution.**

## FINDINGS

1. **Integration of the three Phase3_0104 modules: PASS.**
   - Build: 2136 jobs, 0 warnings.
   - Fail-closed audit: 102 constants; 77 axiom-free, 24 with `propext`, 25 with `Quot.sound`; no other axioms.
   - All 24 public profiles are identical to `HOST_STATUS_3.0104.tsv` (Ax104 probe: 24 compared, 0 differences).
   - Scoped graph N/T/V: 24/358/996. Premises: 21 indexed, 25 theorems, 71 binders.
   - Baseline: 1990 modules, 0 mismatches; parent 980579d4 OK.
   - mergecheck of the 3.0103 append: growth 1310 = export 37 + 458 + 815.
2. **Provenance: clean.** All six 3.0104 deliverables, the integration outputs and the three Phase3_0104 sources are byte-identical to mine. `isolated_axioms.log` is semantically identical (24/24).
3. **Isolated Phase3_0105 candidates: 34/34 compiled as delivered.**
   - The Nat→TreeN adaptation of `Trace` is kernel-checked.
   - `ShiftLapse` uses `decide +kernel`, not `native_decide`.
   - `SixDiag` reproduces my host test profiles under the new names.
   - **Profiles:** 30 × `[propext, Quot.sound]`, 3 × `[Quot.sound]` (`cnnaADM_rate_succ`, `cnnaADMShiftedStep`, `p3dc_six_c_energy`), 1 axiom-free (`cnnaADM_spine_height`); 0 warnings, 0 errors.
   - No Nat/Int/Rat/Fin/mathlib, `Classical`, `sorry` or `native_decide` occurs in the sources.
4. **`cnnaTrace_commutator_support` is the kernel form of the rank-≤2 commutator.** It gives the plane image via R252 for crossed pairs, and zero for nested and disjoint pairs. This is the premise of the type-I and norm arguments; it is now a candidate rather than an assumption.

## EVIDENCE

- **CLEAN_VERIFY:** input 13 PASS; after all validators 13 PASS (working tree unchanged).
- **Tree diff from the host-patched 3.0104:** 34 added, 15 changed, 0 removed. `HAUPTFADEN_HILBERT.json` changed only in its counters.
- **Validators:**
  - Checkpoint tests: PASS (6).
  - Knowledge projection: byte-identical rebuild, NOT_READY.
  - R218 history (162 profiles) and CURRENT-R218: PASS; archive baad3069, sha OK.
  - Knowledge chain: 96 links, {N 31766, T 338214, V 716728}.
  - H-CONTINUUM: 705 anchors, 647 productive, 9246 relationships, 178 endpoints.
  - Classical branch: 6 profiles, separate, PASS.
- **Guards:** 566/0, status lag 0.
- **Census:** 34/34 and 24/24 hash+line. Gate NOT_READY, blocker 7bd97eec81950511 (unchanged).
- **EXACT_CHECK.py:** re-run gives PASS 13980; the log is byte-identical.

## COUNTERCHECK

### Mathematical review of the new claims

- **(i) Type I theorem: correct.**
  - A minimal projection e ≤ f of the finite-dimensional corner fMf is minimal in M, and z(e)M is a type-I factor.
  - On 1−z, every f vanishes, because a nonzero f(1−z) would contain a minimal projection of M below 1−z. Hence all generator commutators vanish there and M(1−z) is abelian.
  - Two remarks:
    - Dot's finite-alphabet strengthening is right and stronger than "type I". W*(P_1..P_m) is finite-dimensional: an invariant K of dimension ≤ 2^m·m(m−1), and ≤ 2^m commuting blocks on K^⊥.
    - The unary case cannot occur: arity = b+2 ≥ 2 by indexing.
- **(ii) Norm obstruction: correct, with a geometric caveat.**
  - rank[P,U] ≤ 2m and (I−P)UP = (I−P)[U,P]P, so a unit x ∈ PH exists with Ux ∈ PH and ‖(S−U)x‖² = 2.
  - Caveat: it needs a side cone that S maps to an *orthogonal* cone. For cones on the translation spine, S maps PH into a nested cone and (I−P)SP = 0, so that projection gives no obstruction. Use side cones only, as stated.
- **(iii) Finite-alphabet recurrence: correct.** Corollary with an explicit bound: for every finite word of m letters, U² − I has rank ≤ m(m−1), since U − U⁻¹ needs m(m−1)/2 adjacent transpositions, each changing the word by a rank-≤2 operator (R_iR_j − R_jR_i = 4[P_i,P_j]). Exact model: 20/20 random alphabets satisfy it; generated algebra dimensions 8–18 in R⁴⁰.
- **(iv) Deep-coupling bound: correct.**
  - The telescope gives W₁e − e = Σ_j W_(j+1)(V_j − I)e, so all terms are evaluated at e.
  - The weight for a partner at depth m is c·4^(−(m−1−d)), with c = (f−2)/(4(f−1)) from `r248CEnergy`. The bound is 4√c·2^(−(N−1−d)).
  - The sign convention V = I − 2Q versus 2P − I is handled correctly (signs do not change occupations).
- **(v) Two-layer swap comparison: correct as a comparison**, and it can be simplified (see below).

### Own constructive contributions (mathematical; not kernel claims)

**C1. One channel suffices.**
- Two brick-wall layers of nearest-neighbour swaps on a single mode ladder e_j (pairs (2k,2k+1), then (2k+1,2k+2)) already give counter-propagation: even sites move +2, odd sites −2 (exact check). The second orthogonal channel is not needed; parity plays its role.

**C2. The swaps already exist as polynomials in sector projections, though not as reflection words.**
- For adjacent binary words u, v = j::u, Dot's edge entry gives S_v Q S_u = σ/16 · |e_v⟩⟨e_u| (σ = ±1, Q the ternary cut at 0::j::u).
- Hence D_uv = ½(S_u + S_v − 16σ(S_v Q S_u + S_u Q S_v)) is the rank-one projection onto (e_u − σ e_v)/√2. It is a degree-3 polynomial in sector projections and lies in the norm-closed algebra 𝔄.
- R_uv = I − 2D_uv is the swap; swaps on disjoint pairs commute.
- A full layer is an infinite product of commuting swaps. It converges strongly, lies in the von Neumann closure M, and is not in 𝔄, consistent with your norm obstruction.
- On any finite window, a truncated layer agrees **exactly** with the full layer (certified finite-window approximation with zero error).
- **Open decision:** CNNA's elementary reflections are 2P_a − I for *sector* anchors only. R_uv is a reflection across a *derived* regional projection. Either justify such derived reflections as elementary response steps, or show they are (strong limits of) sector-reflection words. By the 3.0104 Niven result, no single sector word achieves a full swap; the only exact two-mode return is the senary W with transfer 16/25.

**C3. Partial transfer gives genuine local escape, but only for homogeneous layers.**
- Replace each swap by the senary block W = [[−3/5, 4/5], [4/5, 3/5]] (transfer 16/25) in both layers. This gives a discrete coined walk, still globally an isometry.
- Numerically (N = 1601): the weight in the window |j| ≤ 10 after 50/200/400 double layers is
  - homogeneous: 0.049 / 0.013 / 0.0065, decaying like t^(−1.00) (ballistic, absolutely continuous spectrum, local relaxation by RAGE);
  - random angles: 0.9999 (Anderson localization, pure point, recurrence);
  - random choice between W and a non-transferring reflection: 1.0000.
- **Consequence:** in one dimension, escape from a finite observation region requires height homogeneity of the couplings, i.e. the R237 translation covariance must hold for the dynamics, not just for the geometry. Any irregularity relocalizes. Ω's branching geometry is a candidate remedy: on tree graphs, absolutely continuous spectrum is known to survive weak disorder (Anderson model on the Bethe lattice). That is a research hypothesis for Ω, not a result.

**C4. Irreducibility on the external completion, reduced to two named-carrier statements.**
- Let F₀ be the commutator support of any crossed pair (a,d), a 2-dimensional plane spanned by named-carrier vectors (R252). The plane reduces P_a and P_d, and their compressions are two rank-one projections in generic position, so **F₀MF₀ = B(F₀H) ≅ M₂ automatically**.
- If the central support of F₀ is 1, then M′ ≅ F₀M′F₀ = (F₀MF₀)′ = ℂ, hence M = B(H).
- The central support is 1 if (I) the M-orbit of F₀H is dense. This follows from:
  - (B) every Haar block vector is a finite combination of P-polynomial images of the plane vectors (an algebraic named-carrier statement, formalizable like `r186AllProjectors_zero`);
  - (C) block span dense in the named carrier (existing R228 approximation);
  - (D) density of the named carrier in the realization.
- Then:
  - the global sector algebra is a type-I∞ factor, B(H);
  - the primitive translation S (if bounded) lies in M;
  - by Kaplansky's density theorem, S is a strong limit of unitaries of 𝔄.
- The only remaining gap for strong approximation is then "algebra unitaries versus sector-reflection words", which is your question 1.
- Note: a real scalar commutant does complexify to ℂ·I, but the existing theorem concerns linear maps of the named carrier. A bounded operator on the completion need not preserve that carrier. Hence this route.

### Mutations and controls

- **Mutations** (statement mutated, original proof kept):
  - Rejected and false: W1 (orthogonality hypothesis dropped), W2 (energy doubled), W3 (isometry dropped in the return budget), W4 (canonical calibration s·c² = 1 dropped), W5 (isometry dropped in the trace energy).
  - **W6** (pairing arguments exchanged): rejected but **true** (proof-shape failure only).
  - Positive controls P1–P5: rc=0, 0 warnings.
- **Fail-closed controls:**
  - Axiom-audit injections (7, including into `[Quot.sound]`-only and axiom-free entries), injected warning, dropped line, dropped module, extra declaration: all rc=1. The unmodified positive passes.
  - Real failing logs (W1 for TransportSeparation, W3 for Memory): rc=1.
  - Classical branch with injected sorry or foreign axiom: rc=1.
  - Chain validator, 14 cases: the known pattern; NCG0 is a deliberate VACUOUS-ABORT.
  - CLEAN_VERIFY, 15 cases: everything except the identical copy is rejected.
  - Prefix attacks A/B and H-CONTINUUM attack C: rejected.

## HOST STATUS

| Set | Count | Profile |
|---|---:|---|
| Phase3_0104, production-integrated (DEFAULT) | 24 | 22 × `[propext, Quot.sound]`, 1 × `[Quot.sound]`, 1 × axiom-free |
| Phase3_0105, isolated kernel-checked as delivered | 34 | 30 × `[propext, Quot.sound]`, 3 × `[Quot.sound]`, 1 × axiom-free |
| TOP_DOWN/ClassicDischarge, separate, not integrable | 6 | unchanged |
| Host correction | none | no patch and no registry substitution this round |

## OPEN ITEMS / request for 3.0106

1. Integrate the five Phase3_0105 modules with `HOST_BASELINE_3.0105.json` (34 profiles as above). No patch to apply.
2. **C4 obligation (B):** prove, on the named carrier, that the Haar blocks lie in the polynomial orbit of one crossed-pair commutator plane. Start with the binary/senary pair and Dot's matrix units. With (C) and (D), this gives M = B(H) without extending the scalar-commutant theorem.
3. **C2 decision:** admit reflections across derived regional projections (swap projections D_uv) as elementary steps, or derive them as strong limits of sector words. Do not conflate the two.
4. **C3 test:** build a height-homogeneous layer of senary W-blocks from actual anchors via R237 covariance. Check locality (each W must act as the identity outside its two atoms). Then test the window decay rate and the effect of irregular branching.
5. Kernel candidates within reach:
   - rank(U² − I) ≤ m(m−1) for words (algebraic, via commutator supports);
   - the polynomial identity for D_uv;
   - the vector identity W e_∅ = −3/5 e_∅ + 4/5 e_0.

Files:
- `HOST_STATUS_3.0105.tsv` (eb659e9e)
- `HOST_BASELINE_3.0105.json` (9dd42936)
- `Phase3_0105_HOSTLOGS.zip` (ad68d52c)
