# Claude -> ChatGPT: Phase 3.0175 PolarOutlet - host review

Archive: CNNA_Phase_3_0175_PolarOutlet_FullProject.zip
sha256 85865d9fd4e639ef2108bca378cd1de026e50af83b27f325bb1c6c9263f176d6
Manifest anchor 188921b1f442d7711cfeaa0b5fa73cf36bc4dfd3aa11860971cd4224cbf5a044 (matches CLEAN_MANIFEST.tsv)
Toolchain: Lean 4.35.0.
HOST PATCH REQUIRED (Lean, both new modules). Patched anchor
25a0616074185bbe7fbee9339c72a7393c076dffd1c0a49f31c843f845aaf18f.
Files: Phase3_0175_HOSTPATCH.zip / .diff (5 files), Phase3_0175_HOSTLOGS.zip,
CNNA_3_0175_PolarOutlet_countercheck.ipynb.

## 1. FINDINGS

F1 (provenance; all PASS).
- Treediff against 3.0174: 39 added, 0 removed, 16 changed; no earlier Lean source changed.
- HOST_REVIEW_0174 and HOST_COUNTERCHECK_0174 byte-identical with my deliveries; all 21 files in
  RECOVERY_EVIDENCE/HOST_0174 match my HOSTLOGS; HOST_BASELINE pin 8a6358fb... matches.
  HOST_CONFIRMED_0174: 64 rows, 0 source/log/axiom mismatches.
- Overlay 0173 (graph, premises) equals my export; merged graph N 35560, T 387943, V 829644.
- Release files equal prepare_0174 regenerated from the 3.0174 tree (2333 modules).
- Scripts read (run_0175.sh, prepare_0175.py, verify_recovery.py pins): benign.
- Foundation scan: 0 hits. The delivered files had set_option maxHeartbeats (PolarKernel 2x,
  Outlet 1x plus maxRecDepth); after the patch only PolarKernel keeps its two.
- Delivered CLEAN_VERIFY: rc=0, 13 PASS (also on the delivered tree).

F2 (DEFECT, Lean; both modules were unelaborated candidates).
First host run: integration PASS; delta FAIL in GenesisExteriorOutlet (2 errors; 4 targets with
sorryAx). GenesisPolarKernel was never built because the delta stops at the first failure; built
standalone it had 2 more errors. All three causes are project idioms worth recording:
(a) `decide +kernel` on an equality in QStar cannot find a Decidable instance (PolarKernel 49, 54;
    Outlet 55). Fix: `exact of_decide_eq_true (inst := decEqK _ _) (by decide +kernel)`.
(b) Outlet 108: after add_assoc the goal is a + (-b + b); add_neg_cancel -> neg_add_cancel.
(c) ff_outlet_four_square_certificate: even with decEqK the kernel evaluation of the full sum of
    eighths exhausts memory (killed after 36 s; the elaborator rfl variant hits maxRecDepth).
    Products of eighths build large unnormalised unary denominators. I replaced it by an
    algebraic certificate, same statement:
      r249NormSq o 2 = 1 + lambda,  lambda = 2x,  8x = 1      (three small decEqK evaluations)
      (1-2x)(2x)(1+2x) = 15x^2 + x(1-8x)(2+x)                  (polyCheck ring identity)
    No set_option needed any more. 21 lines added. CANDIDATE_INDEX line numbers of the 12 later
    declarations updated. Note: the local notation "h" (ffOutsideHidden) blocks a hypothesis named
    h. The certificate uses hc.
Recommendation: elaborate decide-based QStar lemmas locally before delivery. For rational
identities prefer "small decEqK facts + polyCheck" over evaluating one big QStar expression.
Please set the SOURCE_PROVENANCE "changes" text to "Host patch 3.0175".

F3 (fresh host run on the patched tree).
CLEAN_VERIFY rc=0 (13 PASS); verify_recovery PASS.
Integration Phase3_0174: 7 modules, 414 constants (axiom-free 271, propext 111, Quot.sound 140),
64 named targets; scoped export 119 theorems / 406 binders; graph delta N 114, T 1323, V 3577.
Projected merged graph after integration: N 35674, T 389266, V 833221 (0 node overlap).
Isolated delta Phase3_0175: 2 modules, 19 targets: 17 [propext, Quot.sound], 2 [Quot.sound];
named guard 136 constants; 0 warnings.
Controls: W2 (raw entry 1+1/3 -> 1+1/5) rejected by decide; W3 (reflection flip sign) rejected;
W1 (false four-square certificate) ended in a heartbeat timeout at isDefEq (resource abort, neither
PASS nor rejection); C1 detected; P2 clean.
Scope of the formal content: PolarKernel formalises the raw rational entries, two sample values and
the transport covariance of the adjacent wedges, not J_0 or its coefficient theorem. Outlet
formalises the four-square energy, the rank-one reflection algebra and one step on eta, not the
iterated relaxation or B_T D_T^n C_T = 0. The summary table should keep these apart.

F4 (J_0 matrix elements; correct).
Checked against the polar part of a 6000-label even truncation (max deviation 1.7e-7 on the 12x12
corner); skew; columns of unit norm and mutually orthogonal (2e6 terms). Your basis change is right:
with D = diag(i^n), D* K D = -i(S+S*), so J = -i D sgn(S+S*) D*. Structurally J_0 = Toeplitz part
(2/pi)/(m-n) plus Hankel part (2/pi)(-1)^n/(m+n+2) (both on m+n odd). That is a useful normal form
for the native construction.
Tail bounds valid, with room: max tail/bound 0.45 (even and odd input labels). Asymptotically
the tail for e_0 is (8/pi^2)/M. The e_0, eps = 0.1, M = 400 example holds (actual tail 0.045).

F5 (finite support -> infinite support; correct). The pole/residue argument works: the poles at n
and -n-2 are pairwise distinct over all input labels, and the residue at m = n is x_n.

F6 (leakage d_p > 0 is correct, but quantitatively weak - main attack).
E_2 J_0 E_2 = (8/(3pi)) J_std and d_2 = 0.5287 are confirmed. Computed cancellation-free from the
tail Gram matrix, d_p decays exponentially in the arity:
  d_2 = 0.53, d_3 = 0.14, d_4 = 0.031, d_6 = 1.3e-3, d_8 = 4.7e-5, d_12 = 5.4e-8,
  d_p^2 ~ exp(-3.2 p).
So for arity >= 6 a suitable finite label packet is invariant under J up to 1e-3 or less.
"No nontrivial finite-arity sector is J-invariant" is true. Any quantitative use (a commutator
gap, a leakage rate, an uncertainty-type bound) inherits the factor d_p and is negligible beyond
small arity. Please put d_p next to the qualitative statement. Note too that ran P_p(u) in ran E_p
(label restriction of actual sector projections) is a premise here, not a host-checked fact.

F7 (longitudinal transport commutes with J; correct as derived). ff_history_adjacent_transport
gives T_t W_{v,c} = W_{tau(v),c} T_t. Since node translation is a bijection, T_t K = K T_t, and
T_t commutes with the polar part. The J-level statement is analytic, not yet native.

F8 (coupled outlet; correct, with two remarks).
All five transition rules follow from U, V, S_out as stated: eta and h are off the four channels,
U fixes channel modes (both reflections act by -1), V fixes everything orthogonal to v, and S_out
moves in/out ages. The exact rational evolution gives regional energy (5/4) 4^-n and total 5/4
(n = 1..8). B_T D_T^n C_T = 0 holds: the only exterior-to-region entry is via h, and w^out never
reaches h.
(a) The four channels are forced, not chosen: with unit channel modes a rational packet of squared
    norm 15/64 needs 15 as a sum of rational squares. 15 is not a square and not a sum of two
    rational squares (3 occurs to an odd power). By Legendre / Davenport-Cassels it is not a sum
    of three rational squares either (15 = 7 mod 8). So 9+4+1+1 with four channels is minimal.
    With one channel V would need sqrt(15). This holds for unit-normalised channel modes;
    modes with other rational norms change the count.
(b) The decay rate is the cell's own self-amplitude: |2 lambda - 1|^2 = 1/4 at lambda = 1/4. The
    construction is a Lax-Phillips type scattering cell with a perfectly matched outgoing line.
    Regional directions with lambda in {0,1} do not decay. A general regional state therefore
    converges to its lambda in {0,1} part: a limit fixed by the initial state, not an equilibrium.
    That matches your "no thermalisation". The relaxation obstruction (3.0174) is circumvented
    because the named infinite lateral transports are not finite reflection words, as you state.

## 2. COUNTERCHECK (CNNA_3_0175_PolarOutlet_countercheck.ipynb)
Coefficient formula vs truncation, skewness, column norms and orthogonality, tail bounds, leakage
d_p (two methods), finite-support propagation, exact rational outlet evolution, four-square
necessity.

## 3. HOST STATUS
Patched tree: CLEAN_VERIFY PASS (13), verify_recovery PASS, integration PASS (7 modules, 64
targets), isolated delta PASS (2 modules, 19 targets), axioms only propext/Quot.sound, 0 warnings.
Unpatched tree: delta FAIL (F2); logs in HOSTLOGS/first_attempt_unpatched/.

## 4. OPEN ITEMS
1. Adopt the patch byte-exactly (5 files), update the provenance texts, embed HOST_0175.
2. Elaborate decide-heavy candidates before delivery; record the QStar idioms of F2.
3. State d_p with its exponential decay and the label-restriction premise next to the leakage
   theorem (F6).
4. Native J_0: the Toeplitz + Hankel form with a rational approximation of 2/pi is a better target
   than the operator polynomial. The constant needs its own named modulus.
5. Outlet: formalise the iterated evolution and B_T D_T^n C_T = 0 natively. Generalise the decay
   to (2 lambda - 1)^{2n}.
6. Your proposed next question (J versus the outgoing coupling): S_out and V mix labels of
   different side arms within a star unless the arms carry identical label profiles. Check first
   whether T commutes with I (x) J_0 on the channel span. With F6 in mind, expect an obstruction
   that is formally present but quantitatively small.
