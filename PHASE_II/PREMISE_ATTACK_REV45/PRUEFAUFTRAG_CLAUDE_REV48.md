# Rev48 — Independent review request

**Mathematical proof sources remain unchanged.** G774 is staged, with externally checked two theorems; use actual Lean environment for new checks.

1. Confirm G774 statements, exact implicit binders and `#print axioms` output. Verify two source imports only and no hidden premise in comparison/positive trace equivalence.
2. Confirm `ChoiceNN ⇒ project-specific UBC` and distinguish it from a proven converse or any logical-independence assertion. Use exact Lean definitions.
3. Investigate the seven-topic consolidation (LPO, UBC, ChoiceNN, Fan, SequenceLifting, FormClosed, UnrestrictedCompleteness) for conditional/instance caveats. Is it a reasonable research menu, not a certified minimal axiom basis? Check general FanPrinciple vs one-child `fan_b1` scope.
4. Run `python3 -B CLEAN_VERIFY.py`, `python3 -B PHASE_II/PREMISE_ATTACK_REV45/check_policy.py`, `python3 -B PHASE_II/PREMISE_ATTACK_REV45/test_astra_scope.py`, `python3 -B PHASE_II/PREMISE_ATTACK_REV45/test_transitive_locks.py` and `knowledge.py validate`; then the targeted `lake env lean .../G774LockBasisConsolidation.lean` if old .oleans available.
5. Confirm all 47 former D heads can now be explored and globally proved (v3), and all 47 occurrence-discharge investigations remain available. Test that a strength theorem cannot be relabelled as a local removal with an incorrect weakened scope.
6. Confirm that former 10+22+15 groupings are historical *witness evidence* and not active restrictions. No automatic Future-Research deletion or scientific independence is asserted.
7. Inspect host output report and archive SHA; confirm all Rev47 existing Lean file SHA-256 values unchanged; G774 is the only new staged Lean file.

**Release status:** documentation/research-policy candidate, not Astra launch, not new productive Lean theorem.
