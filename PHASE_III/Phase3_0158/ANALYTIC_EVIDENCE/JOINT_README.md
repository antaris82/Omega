# Finite histories with both original response cuts dark

This addendum works on the named Ω Response carrier for the fixed 180-step
construction (180 reflections and two translations per iteration). It
proves that the two original full cuts are disjoint, not merely that the
two recorded lines are orthogonal. Their simultaneous dark projection is
the explicit operation D = I - P_L - P_R.

For a positive-delay slot i, let u_i be the backward unit mouth precursor.
The Gram entry of the available dark rows is computed on the actual carrier:

    G[i,j] = delta[i,j] - B(P_L u_i, P_L u_j) - B(P_R u_i, P_R u_j).

A finite coefficient certificate Gg = f constructs a dark state realizing
the specified signed samples, with exact energy g dot f. The residual
identity proves that this is the unique energy-minimizing dark state. A
null vector with Gg = 0 and g dot f nonzero certifies non-realizability.
These are proof-carrying implications, not a general rank decision
procedure, a pseudoinverse construction, or a full range equivalence
on the intrinsic scalar carrier. Unlisted slots are not constrained
unless declared as additional zero samples.

There is also a joint energy lower bound that requires no solve: for the
unconstrained finite-history minimizer y, joint darkness adds at least
the sum of the energies visible in P_L y and P_R y.

For the first two slots, the Gram matrix is exactly (5/9) I. Both signed
mouth amplitudes can be prescribed simultaneously by a doubly cut-dark
state, with minimum energy (9/5)(f_L^2+f_R^2). This does not impose
initial forward-bank darkness or imply a physical event.

The build is isolated, not a full build of the 3.0157 integration.
Lean 4.35.0 reproduces the detached modules against the compiled CNNA
carrier and the three pinned, previously delivered review ZIPs. Run:

    bash VERIFY_JOINT.sh /path/to/compiled/CNNA/.lake/build/lib/lean \
      /path/to/CNNA_Autonomous_Detector_180_Lean_Review.zip \
      /path/to/CNNA_Original_Cut_Visibility_Lean_Addendum.zip \
      /path/to/CNNA_Finite_Record_History_Lean_Addendum.zip
