# Stationary source classes, deterministic mixtures, and the event gap

## Native bilinear balance

The fixed binary–ternary Response step preserves the pairing of **two** driven trajectories, not only the energy of one. In the actual mouth plus transverse-memory plane, the native identity is
[
  b_j	ilde b_j+q h_{j+1}	ilde h_{j+1}
  =a_j	ilde a_j+q h_j	ilde h_j,qquad q=7/16,
]
in the normalized memory coordinates from the previous test. The Lean proof uses intrinsic coefficients and the actual isometry of the named Response operation. It telescopes over all finite common-length lists. The output list is identified with the real Ω bank (in reverse order because of the advancing age, with one additional inlet slot at the endpoint). No scalar filter is substituted for the carrier proof.

For the trajectory and its copy shifted by any fixed lag (k<N), the identity gives exactly
[
 sum_{j=0}^{N-k-1}(b_j b_{j+k}-a_j a_{j+k})
 =q(h_0 h_k-h_{N-k}h_N).
]
For (|a_j|le A), the recurrence (h_{j+1}=a_j-3h_j/4) gives (|h_j|le H=|h_0|+4A); the discrepancy divided by (N) is at most (2qH^2/N). These real-limit consequences are analytical. Thus **every bounded source for which the lag-zero and lag-one Cesàro moments (m_0,m_1) exist** has stationary mean energy responses ((m_0+m_1)/2) and ((m_0-m_1)/2) for the overlapping phase analyzer. This includes all periodic drives and does not assume probability, stationarity of every source, or a full density-operator model.

## Constructive realization of mixtures at the moment level

The native concatenation formulas say exactly: square sums add; adjacent-product sums add except for the single product of amplitudes across the seam. For each fixed lag (k), at most (k) products cross an interior seam. For uniformly bounded sources the error per seam is bounded by (kA^2).

To realize a finite convex mixture without randomness, in cycle (n) concatenate prefixes of lengths (lfloor nlambda_ifloor) from source (i), with nonnegative (lambda_i) summing to one. Each positive-weight prefix grows, the number of seams after (m) cycles is (O(m)), the accumulated length is of order (m^2), and the unfinished last cycle is (O(m)) samples. Therefore every fixed available moment of the sequence is the corresponding weighted moment. This is a deterministic construction of a source sequence, not a reset of the Response detector; its exterior memory runs through all seams. The infinite concatenation and limits are analyzed here, not kernel-checked. This realizes convex mixtures only at the tested moment level, not as a theorem about mixtures on the full source algebra.

## Exact event test at both pairing origins

Two six-period drives with respective initial memories (18248/3367) and (-16136/3367) return exactly to those memories after every period. Their six cyclic source autocorrelation sums agree: ((18,0,9,0,9,0)), covering every integer lag by periodicity. The emitted periods are
[
 (-2,1,-2,1,-2,-2),qquad (2,-2,-1,-2,-1,-2).
]
For either pairing origin (three disjoint adjacent pairs per period), marking a channel whenever its native packet projection is nonzero gives the respective counts ((3,2)) and ((2,3)), although the energy rates of the overlapping analyzer are the same ((3/2,3/2)). The calculation uses the exact sharp-strip criterion (u+v
e0) or (u-v
e0) for adjacent output entries (u,v). It rules out using this count of nonzero packet entries as the missing DRP identification on the moment class. It does not rule out a detector with genuine event registration, or a model that uses source information beyond all two-point moments.

The next proof obligation is to derive a physically discriminating, stable transition into the fixed protected record channels, and then identify which preparations and properties of the transition yield a calibrated event count. Defining the count by the energy weight would not derive that transition.

## Verification

Lean 4.35.0, hash-verified CNNA 3.0177 archive, with the previous native DRP overlays. Targeted dependencies: 50 rebuilt and 1,032 source-matched caches. No full build or production integration. Seven native endpoints audited: only propext and Quot.sound. Three exact rational/integer witness statements audited in a separate Lean Std checker; they expose Classical.choice and are not imported by the native module.
