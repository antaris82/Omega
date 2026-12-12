# Two distinct wandering records for the first shared-mode contrast

## Native construction

This review replaces the adjacent slots on one orbit by two orthogonal orbits of the same existing global Ω Response step L. The right label uses the old converted packets r_k. The left label uses actual binary Haar modes at the off-spine addresses 0^(k+2)1 (forward addresses; Lean stores the last letter first). The senary gate fixes each side mode, the existing longitudinal transport moves it exactly one step, and the 66-reflection converter fixes the transported side mode. The last fact is not assumed from disjoint cone labels: the binary shadow of each converter axis is proportional to the Haar mode at its own root and therefore pairs to zero with every side mode under consideration. Both orbits lie in the same actual corrected output, and their cross pairing vanishes at every pair of ages.

The selective capture is independent of the chosen sign. A 15-reflection hop from the left branch into its right child, followed by the reverse 24-reflection sibling route, places the left and right read modes at native side and spine entrance addresses (up to signs). One existing transport and the existing 66-reflection converter complete the capture. The actual list has 105 reflections plus one transport, separate from the three shared-round reflections. No minimum is claimed. Composition preserves the full carrier's pairing; the residual state is not discarded or replaced by the two observed numbers.

On the full evolved state, the two matched-age weights are exactly the first fixed-cut weights at every TreeN age. A later addition at either entrance mode leaves the old matched-age coefficients unchanged. Finite, positive orthogonal label projections use the same finite window for all the ages it contains. Within that window, an isolated mark is recognized by label without supplying its individual age, and opposite-track marks are rejected at every age.

## What is and is not proved

The earlier obstruction applied because the two labels were consecutive vectors on the same orbit. It does not apply to these two orbits. The finite readout does not prove that the *full* prepared state has no other occupied slots throughout a finite aperture. Arbitrary pre-existing input or later background can still occupy additional slots; the statements about exact first contrast concern the matched slots. There is no global provenance rule, no intrinsic choice of aperture, no all-age operator synthesis, no physical time law, and no autonomous trigger. The schedule still switches from shared interaction to capture and then to L; it does not assert that the original second shared round can be freely interleaved with L without disturbing the record.

## Verification

Run `bash reproduce.sh /path/to/compiled/CNNA/.lake/build/lib/lean` under Lean 4.35.0. The source review is detached against the compiled 3.0125 basis and the included verified bridges. IntrinsicLaneRead and GlobalOutput are reused from the 3.0147 independent review. The added modules are SharedRecordSideOrbit, SharedRecordDualCapture and SharedRecordDualReadout. See AXIOM_AUDIT.log. This is not a full build or production promotion of the 3.0154r1 recovery archive.
