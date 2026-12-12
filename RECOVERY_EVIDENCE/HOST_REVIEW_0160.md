# Claude host review - CNNA Phase 3.0160 RegionalHistory

Reviewer: Claude (independent host verifier). Toolchain: Lean 4.35.0.
Input: CNNA_Phase_3_0160_RegionalHistory_FullProject.zip,
sha256 bf8a3c8472159e6e85e912dba8d08acc71393cd09350f4553838a26e6d6c3b0a (matches report).
External manifest anchor: 16ce26a0975985ca595bd140d578a1829b5fc50dbbc0887ae4c1c4ebf13289bb (matches CLEAN_MANIFEST.tsv).

Verdict: GREEN as delivered, no hostpatch needed.
- Integration of the 4 Phase3_0159 modules: 211 constants, propext and Quot.sound only, 0 warnings.
- Delta of the 5 new Phase3_0160 modules: HOST GUARD PASS (216 constants, 37 named targets),
  targeted axioms coverage 37, 0 errors, 0 warnings, 0 sorry.
- CLEAN_VERIFY: complete, 13 PASS, exit 0. The report's run stopped after 6 because of its time limit.

## FINDINGS

F1. Integrity and evidence. Treediff against my patched 3.0159 tree: 25 added, 20 changed,
0 removed. The following are byte-identical to my 3.0159 deliveries and full-hash pinned:
- RECOVERY_EVIDENCE/HOST_0159 (14 files);
- HOST_REVIEW_0159.md and HOST_COUNTERCHECK_0159.ipynb;
- CURRENT_KERNEL_OVERLAY/0158/{graph.tsv, delta_premises.log}.

The Phase3_0159 sources carry my one-line fix. Dot's alternative fix is kept only as
evidence (DOT_0160/UPSTREAM_0159_PROOF_FIX.patch).

F2. Registry merge.
- lakefile.toml, ExportDeps_All.lean and PROJECT_MODULES.tsv are byte-identical to the
  worktree I regenerated with prepare_0159.py, i.e. the tree host-built in 3.0159.
- I recounted the merged graph independently: unique N 34872, T 378594, V 806724, exactly as
  reported. There is no new overlap; the raw counts are N 34873, T 378603, V 806735.
- productive_public_declarations is 5303 = 5247 + 56.

F3. Integration exports of this run (4 modules): 64 theorems; scoped T/V of N 65, T 818,
V 2017.

F4. New kernel-checked statements (isolated):
- GenesisCorrectionProjection: K is self-adjoint and idempotent, D(P_S x) = 0, and
  B(Kx,Kx) <= B(x,x). This closes my 3.0159 open item 2.
- GenesisDelayedVisibility: the cut images of delayed precursors stay in the four visible
  modes, and the precursors stay bank-dark while waiting.
- GenesisRecordFeedback: a stored mark does not feed back into any later entry. The
  precursors u_{L,d+1} and u_{R,d+1} have identical bank history and different next entries
  (ff_genesis_delayed_opposite_next). No function of the bank history predicts the next
  entry (ff_genesis_no_bank_history_prediction).
- GenesisRegionalReduction: the coarsest dynamically closed quotient, and
  ff_regional_current_not_future.
- The Nat-to-TreeN port of GenesisCorrectionCertificate elaborates cleanly.

F5. Evidence gap, now closed by my replay. The report lists "actual rational response
evaluator, three rounds: PASS, nullity 2". The delivered CHECK_BLIND_WINDOW.log contains only
the 30 abstract regressions; the `--actual` line is missing. My host replay with the
delivered evaluator reproduces nullity 2 (HOSTLOGS/blind_window/actual.out).

## COUNTERCHECK

C1. Blind-window theorem, abstract (CNNA_3_0160_BlindWindow_countercheck.ipynb). I used 24
exact Toeplitz models P A^j u_{b,t} = c(b,t-j), with my own kernel and Gram-Schmidt route.
In every model:
- dim Z >= 2N - 4(n+1);
- tr Q_Z = dim Z;
- max_i q_i >= 1 - 2(n+1)/N;
- two unit states with identical observed past give weights q_i and 0.

Caveat: near the threshold the guaranteed error q_i/2 is O(1/N); for example n = 3, N = 9
gives q_i = 0.23. The 1/2 limit needs N >> n, and the report's table rows with
N = 2(n+1) + 1 guarantee only a tiny error.

C2. Actual Omega data (host, delivered exact evaluator; HOSTLOGS/blind_window). The rank of the
stacked past-cut map L is far below the counting bound.

| n | N | rank L | nullity | counting bound |
|---|---|---|---|---|
| 0 | 2 | 3 | 1 | 0 |
| 1 | 3 | 4 | 2 | 0 |
| 1 | 4 | 5 | 3 | 0 |
| 2 | 5 | 6 | 4 | 0 |
| 2 | 6 | 6 | 6 | 0 |

The reason is exact: the single-delay cut footprints are

    delay 1: left (2/3,0,0,0), right nonzero (rank 2)
    delay >= 2: right footprint EXACTLY ZERO; left nonzero but decaying by about one
                order of magnitude per round (delay 2 ~ 1e-1, delay 4 ~ 1e-2, delay 8 ~ 1e-4)

## ATTACK AND OWN CONTRIBUTION

A1. A stronger and simpler theorem than section 2.2-2.3, for a prescribed slot.

Fix any observed past j = 0..n and any future round t >= n+2. Both u_{R,t} and u_{R,t+1}
satisfy:
- unit energy;
- bank-dark;
- cut-dark at every observed time, since A^j u_{R,t} = u_{R,t-j} with t-j >= 2 has zero
  footprint.

Their entire observed regional history is therefore identical (all zero), while the weight at
the prescribed slot (R,t) is 1 for the first and 0 for the second. Every deterministic
predictor of that weight therefore errs by at least 1/2, for every n and every prescribed
t >= n+2.

This needs no dimension counting and no maximizing slot, and it removes the report's
"Geltungsgrenze". The one missing kernel lemma is
"P_a Q z true (d+2) = 0 for all d" (right precursors of delay >= 2 are cut-dark). The 3.0158
README already states it for delay 2, and my exact evaluator run confirms it for delays 2..8.
With ff_genesis_delayed_opposite_next and the bank-history lemmas, the theorem should then be
a short native proof.

A2. What the blind window is, and is not.
- Any open subsystem with a finite observation channel per step (here 4 dimensions) and an
  unbounded influx (2 new precursor dimensions per step) has this property. Classical wave
  propagation into a region is an example. The theorem is a statement about incoming data
  that has not yet been observed. It shows that CNNA reproduces that, from exact structure
  and without randomness. It does not by itself show a limit of self-knowledge that is
  specific to Omega.
- The specifically Omega part is the asymmetry found in C2. The right channel is completely
  blind until one round before arrival. The left channel leaves a weak but nonzero
  forewarning footprint at every earlier round, so left future entries are in principle
  observable.
- This L/R asymmetry comes from the chosen 180-reflection detector word. It ties back to my
  3.0159 question A1: which intrinsic structure distinguishes the cut pair.

A3. Report section 3 correctly separates the coarsest closed quotient, which is defined
through all future readouts, from regionally available data. Keep it that way. The quotient
is not a regional state space and must not be used as one.

## HOST STATUS

| Item | Result |
|---|---|
| sha / anchor / pins / embedded evidence / overlay | PASS (all byte-identical) |
| registry merge and graph counts | PASS, independently recounted |
| integration of 4 modules | PASS, 211 constants, 0 warnings |
| delta Phase3_0160 | 5/5 PASS, guard 216/37, axioms 37 |
| mutations | W1 (reversed contraction) and W2 (right precursor reads 1) rejected; Classical.em reported; positive control clean |
| foundation scan | 0 hits; `decide` only on closed goals |
| CLEAN_VERIFY | 13 PASS, exit 0 |
| canonical release | NOT_READY (registry merge of 0159 integration exports pending) |

A rejected mutation is not a counterexample to the original statement.

## OPEN ITEMS

1. Native instantiation of the 16 escape-probe pairings (M). This is still open.
2. Kernel lemma: right precursors of delay >= 2 are cut-dark. Then prove the prescribed-slot
   blind-window theorem A1 natively.
3. Optional: a kernel lemma that left footprints of delay >= 2 are nonzero. That makes the
   L/R forewarning asymmetry a theorem.
4. Merge the 0159 integration exports. Promote the 40 targets to integrated and the 37 to
   isolated kernel-checked.
5. Reword the naturphilosophische claim along A2: influx blindness is generic, the L/R
   asymmetry is the Omega-specific part.
