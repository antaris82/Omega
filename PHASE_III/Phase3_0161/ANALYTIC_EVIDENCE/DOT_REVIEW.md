# Phase recovery from two protected CNNA records

The left mark is the actual binary mode at root-first address 0001. The right mark is the actual converted packet at root-first address 000. The two states compared are the sum and the difference of those marks, normalized to the same unit energy in the real Hilbert realization. The storage readout is the existing left mouth, not an observable introduced for this comparison. The only extra operation is a single primitive quaternary reflection. No reverse of any acquisition step, nor transport, is used.

## Reproducible findings

At root-first cut 0001000, the carrier proof evaluates the two signed left-mouth reads for the individual modes: -47/48 and -3/128. Squaring the reflected sum and difference, and dividing by their shared initial energy 2, yields exactly 148225/294912 and 134689/294912. Their difference is 47/1024. The proof uses the actual R249 ancestor pairings and the deepest compensated bank band: the chosen cut lies inside all four converter fronts, making the local converter coefficient exactly 9/4.

The independent exact-rational replay also finds a stronger, shallower cut at 00010: 529/1152 against 9/128, a contrast of 7/18. The sibling 00011 reverses that contrast; 00000 has no contrast. The script checks the corresponding co-moving cuts at five packet ages, recording exact rational values without floating point or tail truncation. The stronger shallow numerical result is separate from the targeted Lean proof.

This is an interference readback of coherent persistent marks, not a demonstration of either a physical outcome or a transition law for the storage process. The test does not claim that the reflection leaves the original protected storage unaffected, that arbitrary real-world readout operations are available, or that it can be inserted in the unmodified autonomous recurrence.

The complete untouched 3.0160 baseline is included. The small private-coefficient export patch changes no existing declaration and enables the witness to reuse the already verified bank overlap proofs. New research modules and independent audits are delivered separately from the baseline. This is a targeted Lean replay, not a new full Lake build.
