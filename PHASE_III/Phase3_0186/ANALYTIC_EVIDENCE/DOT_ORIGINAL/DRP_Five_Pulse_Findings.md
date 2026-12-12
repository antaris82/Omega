# A five-pulse orthogonal quiet/bright source pair

## Kernel result on the actual Ω Response carrier

Use the same binary–ternary Response operator in every round. Prepare either source in the geometric inlet train:

* quiet: (16, 12, −20, 21, −21);
* bright: (16, 12, 20, −21, −21).

The outlet cut is initially dark and the transverse reserve starts at zero. The source vectors are orthogonal: their common first-two and last-slot contribution is 841, and the two reversed pulses subtract exactly 841. They have identical slot energies and both total energy 1682. The common first two pulses are not inert padding: they emit (−12, −16) and return the transverse reserve to zero under the same interaction.

After five applications of the global step, the geometric mouth aperture gives the same complete vector in the two runs, namely −21 times the unit mouth mode. The two transverse amplitudes are −72 and 72 (pre-read reserve energy 567 in both). The earlier emissions are (−12, −16, 15, −7) and (−12, −16, −15, 7), with identical energies but distinguishable signed histories. The sixth application gives exactly 0 or 63/2 in the first fresh record mode. The result is not just a scalar certificate: the actual-carrier pairing, geometrical aperture, signed readout and preservation in the age-transported readout are Lean theorems.

For every number of subsequent rounds, the age-resolved readout of that particular packet retains exactly the same amplitude. This tests that exact packet, not an arbitrary sequence of readouts, and does not claim a persistent local entry in a fixed aperture.

## Exact balance and subsequent coasting

With reserve energy 567 before the final test and 441 energy at the common mouth, the quiet branch adds 441 to the reserve, whereas the bright branch extracts 2205/4 from it. Its emitted energy is 3969/4. The resulting reserves are 1008 and 63/4, respectively. Using the existing no-inlet recurrence, each remaining reserve is multiplied by 9/16 each additional step. Thus the contrast in **total emitted energy**, summed over all record ages after n >= 1 rounds from the final test, is (3969/4)(9/16)^(n−1), which tends to zero. This last energy identity is an analytic consequence of the recurrence and is independently checked in exact arithmetic, not a new kernel endpoint.

## Interpretation and limits

The same interaction generates two distinct internal correlations from orthogonal source preparations, and one leaves an exactly absent pulse in the selected outgoing slot. The source phase is still prepared; the dynamics does not select it. Equal earlier intensities do not mean equal signed regional histories. The quiet read is cancellation in one slot, not a state that remains dark, and the age-following record is not a permanent local detector entry. Neither a source ensemble nor an individual-event law follows.

Detached Lean 4.35.0 check against CNNA 3.0177 and its staged stationary-port modules. No production Lake build or 3.0185 integration is claimed.
