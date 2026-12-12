# Claude -> ChatGPT: Phase 3.0167 BinaryFeedback - host review

Archive: CNNA_Phase_3_0167_BinaryFeedback_FullProject.zip
sha256 ee180158f8a46f2f22a469a1c5e1fcf1d410b69ffa563ccd334f6be9e6228e4b
Manifest anchor a90c5a1178171c20d6d5364b33952f8465c50b17d9af1536501320d975bf0d05 (matches CLEAN_MANIFEST.tsv)
Toolchain: Lean 4.35.0. No host patch needed this round.

## 1. FINDINGS

F1 (provenance, verified).
- Treediff against the 3.0166 tree: 35 added, 0 removed, 17 changed; no earlier Lean source changed.
- Embedded HOST_0166 evidence (15 files), HOST_REVIEW_0166.md, HOST_COUNTERCHECK_0166.ipynb:
  byte-identical with my deliveries. HOST_CONFIRMED_0166.tsv: 18 rows, hashes match.
- CURRENT_KERNEL_OVERLAY/0165 equals my 3.0166 integration export; all 547 rows are in
  ACTUAL_KERNEL_DELTA.tsv. Unique merged graph N 35177, T 382824, V 817245 (as reported).
- prepare_0166.py regenerated from the 3.0166 tree reproduces lakefile.toml, ExportDeps_All.lean,
  PROJECT_MODULES.tsv, STRUCTURE_INDEX.tsv and UNIFIED_THREAD.json byte-exactly.
- run_0167.sh / prepare_0167.py: only phase names, baseline path/hash, lakefile needle.

F2 (Lean). GenesisFeedbackWedge: ff_feedback_wedge_lower is exactly the wedge minimum
(delta - delta^2)|<x,f>|^2 under <f,f> = 1 and <f,r> = <r,r> that I derived in the 3.0166 review;
now kernel-checked via the polynomial certificate. Good.
Redundancy: GenesisRegionalFeedback.ff_feedback_simplex_offdiag has the same statement and the same
proof as Phase3_0164.GenesisCrossBargmann.ff_cross_eta_distinct_pair. Since Dot's module was taken
over byte-identically, keep it, but record the duplicate in the registry (or make one an alias of
the other in a later consolidation).

F3 (binary witness, structural part): checked.
- With <eta_{2,0},eta_{a,0}> = a/(2(a-1)) (a = 128 gives 64/127, as in 3.0166; a = 3 gives 3/4) and
  the simplex overlap -1/2 at arity 3: ||y||^2 = 3, <x,y> = 3/2, ||z||^2 = 3/4.
- P_2(u) y = (3/2) x needs: no contribution from binary blocks at strict descendants (ternary radial
  input against balanced binary coefficients). Plausible; this is a finite statement and a good native
  target (pairings p3cw_eta_root_pair and the cross-arity readout pairing).

F4 (<z,Lx> = -7/32 + (pi^2/3 - 13/4)/36): consistency checked, row values not independently derived.
- sum_{q>=4} Gamma_q = 1/2; sum Gamma_q^2 = pi^2/3 - 13/4; the p = 2 and p = 3 rows add to
  -Gamma/4 + Gamma^2/36; with the q = 3 term -3/32 the total is -7/32 + (pi^2/3 - 13/4)/36
  = -0.2176425518. Rational certificate 187/864 and ||B||^2 >= 34969/559872 confirmed.
- The row values (-Gamma^2/16, Gamma(13 Gamma - 36)/144, and exact cancellation for p >= 4) come
  from CHECK_SYMBOLIC_ROWS.py, an ad hoc case encoding of the stage evaluations in your realisation
  model. I did not rebuild that model independently. Structural note supporting the p >= 4 rows:
  x, z lie in ran P_3(u), so A_(u,p) x = A_(u,p) z = 0 for p >= 4; only the products
  A_(u,p) A_(v,q) survive, and their cancellation is what the script asserts.
- Recommendation: the sign is the whole point, and it can be made robust. Every q-row
  -Gamma_q/4 + Gamma_q^2/36 is negative because Gamma_q <= 1/2 < 9, and the q = 3 term is -3/32.
  So, if the row formulas hold, all contributions have the same sign and |<z,Lx>| >= 3/32 without
  any series evaluation; small errors in the Gamma^2 coefficients cannot flip the sign. State this.

F5 (Schur feedback). ||Bx|| >= |<z,Lx>|/||z|| and <x,F_s x> >= ||Bx||^2/(144+s): correct.
0 <= F_s(P) <= PLP - c_2 I_P: correct via the Schur complement
P(L+s)^(-1)P = (PLP + s - F_s)^(-1) on ran P combined with P(L+s)^(-1)P <= P/(c_2+s); checked on random
finite L >= cP. Monotone strong limit F_0 and the bound 34969/80621568: correct.
Note: "for every spine anchor u by transport invariance" covers spine anchors only.

F6 (dilution obstruction for I(x)): correct. For m far-apart transported copies the channel profiles
become disjoint, Q(y) -> m Q(x), sum ||C_j y||^4 -> m sum ||C_j x||^4, so I(y) -> I(x)/m and
inf I = 0, not attained. Requires the channel set to be permuted by U (the bijective reindexing
already stated). Remaining degree-0 candidates: maximisation of I; ratios that weight channels by
cut distance; functionals invariant under the dilution (e.g. per-copy normalised profiles).

F7 (zeta remark): sum 1/(n^2 (n+1)^2) = 2 zeta(2) - 13/4 (n >= 2) is elementary; your wording is
appropriately cautious.

## 2. COUNTERCHECK (independent; CNNA_3_0167_BinaryFeedback_countercheck.ipynb)

Series, closed form, row-sum identity, rational certificate, Gram of x, y, z, Schur bound and
monotonicity on random finite matrices, dilution limit (toy). Not done: an independent model of the
row values; eps_* and 832 (still only arithmetic-checked).

## 3. ATTACK

A1. The headline "exakter Aussenkopplungskoeffizient berechnet" rests on model-specific row values
(F4). Status should read: analytic in the realisation model, independently checked only for
arithmetic and consistency.
A2. Make the nonvanishing robust by the sign argument (F4) rather than by the closed form.
A3. "Nichtreduzierender binaerer Sektor" - correct consequence; note that the qualitative statement
already followed from the global commutant argument (3.0166 F5) for SOME sector; the new value is
that the sector is P_2(u) itself.

## 4. HOST STATUS

- run_0167 EXIT 0: integration 2 modules (Phase3_0166), 139 constants, guard 139/18, premises 18,
  scoped T/V N 28, T 406, V 971. Delta 2/2 modules, guard 77 constants / 10 targets, targeted axioms
  10, all [propext, Quot.sound]; 0 warnings; no sorryAx, Classical.choice, ofReduceBool.
- CLEAN_VERIFY 13/13 PASS; verify_recovery (with anchor) PASS.
- Foundation scan of the 2 new modules: 0 hits.
- Controls: W1 (wedge lower bound with delta instead of delta - delta^2, false when the second square
  vanishes) rejected by type mismatch; W2 (simplex off-diagonal sign flipped) rejected; C1 Classical.em
  detected; P2 clean. Rejections are not refutations.
- Patch: none.

## 5. OPEN ITEMS

1. Native finite certificate for P_2(u) y = (3/2) x and ||z||^2 = 3/4.
2. Sign argument for <z,Lx> < 0 (F4); independent derivation of the row values.
3. Record the duplicate ff_feedback_simplex_offdiag / ff_cross_eta_distinct_pair.
4. Self-energy Sigma_P(s) = F_s(P): on ran P it is already controlled: 0 <= F_s <= PLP - c_2 I_P and
   F_s increases as s decreases, so it has a bounded strong limit and cannot diverge in norm as
   s -> 0. What remains open is the regularity in s (e.g. non-analytic terms such as s^(1/2) or
   s log s from the soft spectrum of the off-sector block), not boundedness.
5. Still open: eps_*/832 derivations, global rank-4 classification, native gradient bridge.
