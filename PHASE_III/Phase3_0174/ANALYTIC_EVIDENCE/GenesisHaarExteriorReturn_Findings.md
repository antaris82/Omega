# A coherent exterior return in the binary–senary Ω response

## Carrier and operation

On the named completed Ω response carrier, let P be the actual binary base projection, Q the actual senary projection through the two binary zero-child steps, and R = I − P. There is no restriction of global Ω to a binary state carrier. Each round is exactly U = (2P − I)(2Q − I), two primitive reflections, applied to the full retained state without reset. The round counter is a word iteration index, not physical time.

The response angle λ on the coupled middle line is 1/4. Its spanning vector is η = e_root/2 + e_child in the actual orthonormal binary Haar modes. Define h = Qη − η/4. Then Ph = 0. The native identities are
- Uη = −η/2 − 2h;
- Uh = 3η/8 − h/2;
- U²η = −η/2 + 2h, and U³η = η.

## Whole-carrier return kernel

Let D be the orthogonal projection onto η. The actual R249C rank-one middle projection gives D x = (4/5)〈η,x〉η. The zero and one angle components of a regional state generate no exterior contribution. The only emitted amplitude is the signed η coefficient, written onto h. For any global input x, the return after emission from Px and n exterior-resident steps is
```
K_n x = P U (R U)^n R U P x = −(3/4)(−1/2)^n D x.
```
Here (R U)^n describes one term in the exact elimination of the complement. It is not a measurement schedule and does not project the physical evolution after each step. The first return is −3D/4, after two rounds (four elementary reflections from the initial state). It is missing if one simply iterates PUP. Both the exact return kernel at arbitrary finite delay and the two-round decomposition are Lean checked. The code uses an explicit recursive multiplier rather than a power notation.

For an arbitrary initially exterior state, the complete first-arrival contribution is also rank one (analytical consequence). With C = RUP and B = PUR, U* = (2P−I)U(2P−I) implies B = −C*. The exterior compression RUR is self-adjoint and has h as an eigenvector at −1/2. Hence the h-orthogonal part emits no signal back into P at any lag under this U. This is specific to the fixed step and fixed region.

As an analytical corollary, discarding the kernels K_n for n ≥ m gives an amplitude error in the instantaneous memory term of at most (3/2)2^(−m) times the largest norm of the omitted regional states. This is an estimate on a memory term in an exact trajectory, not on the long-run trajectory error of an approximate iteration.

## Detector-environment consequence

Choose x = Uη and y = U²η. They agree on every U-invariant quantity, since y = Ux. They have the same entire regional vector −η/2, but equal-norm exterior parts of opposite sign. After another application of the same U, their regional vectors are −η/2 and η. The regional energies are therefore a quarter and all of the common total energy. Since the same two independent Haar entries are scaled, each of the root and child resolved weights also differs by a factor of four (analytical readout consequence of the exact vector identities). The contrast recurs every three rounds. In this example decreasing individual memory coefficients coexist with exact recurrences: leakage is not irreversible relaxation, and no equilibrium or temperature follows.

## Validation

Targeted Lean 4.35.0 build against the verified CNNA 3.0173 project. Sixteen theorem endpoints carry only propext and Quot.sound; no Mathlib, classical choice, or unfinished proofs. This is an independent module, not a full project build or promotion.
