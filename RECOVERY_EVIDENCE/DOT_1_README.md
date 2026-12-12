# CNNA: storing the first shared-mode contrast

## Native carrier and result

The three-reflection shared round produces a first left/right contrast from equal-energy preparations with opposite signs in a regionally dark component. This archive connects that round to the existing protected spine output on the same global named Ω Response carrier. No prepared particles, resets, density matrices, probability law, or thermodynamic equilibrium enter the construction.

The capture is an isometry on the full carrier, not a substitution of measured coefficients for the actual state. The first 15 primitive reflections descend at the left anchor; the reversed 24-reflection sibling route maps the right mode to the left child and preserves the descended left mode up to sign. A single existing longitudinal transport and two existing 66-reflection converters then encode the initial right and left read modes as r_0 and r_1 (up to signs). The implemented capture costs 171 primitive reflections plus one transport, separate from the original three shared reflections. The count is for the literal recipe, not a lower bound or an optimality claim.

Let C be capture, L the existing emission step, and s_b the slot (0 for right, 1 for left). For a state y after the first shared round, the formal identity is
`pair (r_(s_b+n)) (L^n (C y))^2 = pair (e_b) y^2`.
The actual fixed cut projects onto the designated read line on the five-mode family in the theorem. Thus the original one-sided energy contrast is retained at every tested age (indeed for every TreeN age). The output slots are orthogonal; a subsequent input already at the mouth r_0 cannot alter an old slot as it advances. Each marked packet lies in the existing corrected output and is orthogonal to the two original Haar read modes. The latter is not a claim that the entire regional cut projections or the evolution on arbitrary exterior inputs vanish.

## Limits

The sequence is fixed in advance and does not depend on which side is read. It switches from the shared round to capture and then to the old storage step. No claim is made that both regional cuts preserve their first-round readings at intermediate primitive capture steps. It does not show that one unchanged autonomous law, executing the original second shared round as well, records the first contrast by itself. Left and right here label two consecutive orthogonal slots in one wandering output, not two spatially fixed persistent detectors. The result uses slot-sensitive readout; it does not select a fixed all-age regional effect, certify arbitrary incoming backgrounds, decide the provenance of a record, or supply an event postulate.

The hidden relative sign is coherent information; the ability to convert it into a one-sided response is not evidence for relaxation or a KMS state. No temperature is derived.

## Reproduction

Detached source review, never a full project replacement. With Lean 4.35.0, run
`bash reproduce.sh /path/to/built/CNNA/.lake/build/lib/lean`.
The working baseline was the compiled 3.0125 source basis. Prior shared-mode and 3.0144 emission sources are included for reproducibility. The four new modules are SharedRecordCapture, SharedRecordTwoPorts, SharedRecordStoredLabels and SharedRecordProtection. No Mathlib is imported into this proof chain. AXIOM_AUDIT.log records the clean targeted run.
