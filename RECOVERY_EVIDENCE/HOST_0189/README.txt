CNNA Phase 3.0189 (+ annexes 0189a, 0189b) host logs (Claude, independent host verifier), Lean 4.35.0.
Upload CNNA_3_0189b_FoilSelectionNoGo_FullProject.zip
  sha256 7a004e0b45b331c2d0fa96389ff7d388ca2470a64b00dce482051ed4b2dd33ba
Anchor sha256(CNNA_Phase_3.0189/CLEAN_MANIFEST.tsv) = a47f16003ee1406d8952e6a7d2928a09fd4d1447730ae788ba4775af914f6d0a (verified)
No host patch. run_0189.sh PASS on the delivered tree, first attempt (cache: HOST_0188 Lake cache).
run/integration  baseline HOST_0188: 3 modules (Phase3_0188), 37 named targets, 267 constants
                 (axiom-free 191, propext 71, Quot.sound 72); premise and T/V coverage 37;
                 graph delta N 49 / T 835 / V 2951. 2561 Lake jobs.
run/delta        Phase3_0189 isolated: 5 modules, 34 named targets, 235 enumerated constants;
                 per-target profiles [propext, Quot.sound] 31, none 3. delta/olean omitted.
annex_0189a_0189b/  outside-Lake annex candidates compiled as standalone files against the 0189 host
                 build (delta oleans + integration .lake): GenesisFoilAngleCayley 3/3,
                 GenesisFoilSelectionNoGo 14/14, GenesisFoilSpectralSelection 7/7; 0 errors, 0 warnings;
                 profiles only propext/Quot.sound or none (10 axiom-free). Not a Lake/guarded run:
                 the files carry their own #print axioms lines; to be re-run under the named guard
                 after canonical staging.
controls/        W1-W4 rejected, C1 detector live, P1-P3 accepted (SUMMARY.txt).
treediff_0188_to_0189.json  vs delivered 3.0188: 100 added, 4 changed (CLEAN_MANIFEST.tsv,
                 CONTINUUM_RESEARCH/README.md, GENESIS_GUIDE.md docs; verify_recovery.py: 69 pins
                 added, none removed or changed, rest identical), 0 removed.
CLEAN_VERIFY_delivered.log (13 PASS), verify_recovery_delivered.log, run_0189_console.log.
