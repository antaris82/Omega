# A finite Response word writes a persistent spectral readout

Input: SHA-256-verified Phase 3.0138 SpectralTransfer archive, hash
`2f94c2db8236bb9970aebacb2db5707055edb5d450bba313d43241ecb2ea7397`.
The previous fixed detector test kept both outputs in the same binary side macro. Finite marked observations could not distinguish the original Haar levels after the packet had moved away. This construction converts one level into a component that is rejected by a fixed binary cut and accepted by a fixed ternary cut. It uses no strong-sum detector or compact router.

## Exact binary exclusion on the global Response carrier

Use the actual binary Haar modes x at the root of a side macro and y at its designated child w. Fix the two binary labels 0 and 1 of w. Let Q_0 and Q_1 be the actual ternary sector projectors rooted at those sibling children. The sibling cones are disjoint, so Q=Q_0+Q_1 is an orthogonal projection. The common q=3 macro contains the range of Q and both binary modes.

Let B denote any binary spine cut reaching this macro. Work at its anchor, expressing the mode y as the R249 block at address pi for w, and Q_i as the mixed-arity sector at i::pi. Rebase to the original global energy completion by pairing and projection covariance. The ambient root here is the binary spine cut, **not** the root of the local star. In the actual R249 notation, `r249_ancestor_action` and `p3df_ternCEnergy` give
[
  BQ_i y=\tfrac18 A_i\eta_{i::\pi},
  \qquad \eta_{i::\pi}=\tfrac12\eta_\pi+E_i.
]
Here A_0,A_1 are +1,-1 in one orientation, E_0,E_1 are the binary evaluation contrasts at w, and E_1=-E_0, so A_0 E_0=A_1 E_1=y. The displayed recursion is `r249_eta_cons`. On adding the two equations the entire ancestor term cancels, including all ancestors above the original side macro:
[
  BQy=\tfrac14 y.
]
In particular \(v=Qy\) has squared energy 1/4 by projection self-adjointness, and \(r=v-y/4\) has squared energy 3/16. The same proof applies to the binary macro cut. A binary cut that does not reach the macro annihilates its ternary modes if position alone separates the two cones. A ternary spine cut reaching the macro fixes r by nesting. For one unsymmetrized Q_i the ancestor term does not cancel: directly using a one-child residual does not justify rejection by every binary spine cut.

## Actual words and fixed detectors

The reflection in the rank-one y shell is the three-reflection word obtained by the binary cut at w and its two child cuts (`p3de_binary_shell_word`, used in `p3dot_box_word`). For disjoint Q_0,Q_1, the product of their two actual reflections is -R_Q for R_Q=2Q-I. Put E=|y><y| and let V be the square of this five-factor block (the overall minus sign squares away):
[
 V=(R_Q R_E)^2.
]
This is ten primitive reflection factors, with no identity or adjacent inverse padding; the count is not a minimality assertion. On the orthogonal complement of span(y,v) it is the identity because R_E=-I there and that complement reduces Q. In particular Vx=x, since x is binary and orthogonal to y and r. On the plane,
[
 (R_QR_E)y=-y+2v,\qquad (R_QR_E)v=-y/2,\qquad Vy=-2v.
]
Thus V converts 3/4 of y's energy into the binary-dark component while leaving x unchanged. This is a finite reversible word, not a phase deletion. In fact V acts on its two-dimensional active plane as a rotation of order three; merely iterating the isolated V does not make an absorbing detector.

Compose V at position 0 after the existing five-letter (W) (`p3dbFive`) there, and follow by the existing forward geometric U. The interaction part has 15 exhibited elementary reflection factors, with neither U nor any strong limit counted as a reflection. For x at site 0,
[
 VWx=-\tfrac35 x-\tfrac85 v.
]
The two fixed spine cuts P2 and P3 share the downstream anchor at position 1, with arities 2 and 3. Their difference is a projection by nesting. At positive transport steps an output in the ternary macro is captured by P3; its binary projection is computed by the same R249 cancellation for the translated packet. The gate at position 0 sees only exterior signs for later positions, hence the two weights are persistent also under repetitions of the same composed step (UVW):
[
  \|P_2( UVW)^n x\|_E^2=13/25,\qquad
  \|(P_3-P_2)( UVW)^n x\|_E^2=12/25\quad(n\ge1).
]
Before arrival both readouts are zero on the two-mode preparation. No infinite detector sum is used.

On the prepared span(x,y), the pullback of the difference effect after arrival is exactly ( (3/4)W^*|y\rangle\langle y|W). For (x+y)/sqrt(2) and (x-y)/sqrt(2), which have the same initial populations, the downstream difference weights are respectively 147/200 and 3/200; their equal incoherent mixture gives 3/8. This is phase-to-population conversion before transport. It persists as an accessible distinction for a fixed pair of actual cuts, not evidence that phase information was destroyed.

## Verification and limitations

The analytic proof reuses the actual sector/reflection, block, ancestry, and rebase identities, plus the 3.0138 matrix of the five-letter word. The independent Python check includes 1,728 exact rational assertions, with a finite profile sum and a rational Gram model in the coordinates (x,y,Qy); neither substitutes for the ancestry proof. No new Lean target or production change is claimed. The longitudinal direction, two arities and local gate are chosen as an existence test, not selected as physical dynamics. Persistent counts here are energy weights, not individual physical events. Delayed input from upstream and the distinction between an initialized channel and an autonomous reduced law remain. The next exact test should seek full rather than partial routing with actual words or prove a lower bound for the relevant generator family.
