# Finite signed record histories on the actual Ω Response carrier

The transition is the fixed 180-reflection, two-transport operator from the
autonomous detector review. A slot consists of a side and a positive iteration
count (stored as its predecessor). A signed amplitude is a scalar on the
existing carrier, not a probability or a prescribed physical event.

* Backwards-propagated unit mouth modes are orthonormal across different
  slots. Their finite synthesis matches every specified signed amplitude
  and produces zero at every unspecified mouth slot.
* The synthetic state is initially orthogonal to the entire forward record
  bank. Its energy is the sum of squared amplitudes, and it uniquely
  minimizes energy among all states matching the specified samples.
* For any additional cut at which the input must be dark, the squared cut
  norm of the unconstrained minimizer is a certified lower bound on the
  additional energy needed. This is a lower bound, not a construction or
  an equality in the presence of the cut-dark constraint.

The proof is checked with Lean 4.35.0 using the exact carrier and sources
from the isolated 180 review. It does not certify the full production build.
The forward record bank and the original full region cuts are different.
No claim is made that the finite synthesis is originally full-cut dark
or that a physical preparation can program these amplitudes.

To reproduce, use Lean 4.35.0 on PATH and run:

    bash VERIFY_HISTORY.sh /path/to/compiled/CNNA/.lake/build/lib/lean /path/to/CNNA_Autonomous_Detector_180_Lean_Review.zip
