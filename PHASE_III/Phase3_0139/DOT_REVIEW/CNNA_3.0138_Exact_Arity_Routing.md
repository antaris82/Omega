# Exact binary-to-ternary routing with eleven primitive reflections

This analytic follow-up uses the Phase 3.0138 carrier and the R249 ancestry identities rechecked in the preceding symmetric-converter run (verified archive hash 2f94c2db8236bb9970aebacb2db5707055edb5d450bba313d43241ecb2ea7397). The earlier ten-factor word routed 3/4 of a normalized binary Haar mode into the observable difference of fixed ternary and binary cuts. A second complete front removes the remaining 1/4 exactly.

## Two nested fronts and ancestor cancellation

Let y be the energy-unit binary contrast at w, with local child amplitudes A_0=-A_1=1. The node w is inside the selected binary side macro. Let Q_1 be the sum of the two ternary sector projections rooted at its binary children, and Q_2 the sum of the four ternary sector projections rooted at the binary grandchildren. Each front is disjoint internally. Nesting gives Q_2 <= Q_1, and both are contained in the enclosing ternary macro. Write B for any enclosing binary spine cut reaching w and rebase y as the R249 binary block at address pi in that cut.

For the first front, `r249_ancestor_action`, `r249_eta_cons`, and the ternary constant `p3df_ternCEnergy` give
[
  BQ_1y=\tfrac18\sum_a A_a(\tfrac12\eta_\pi+E_a)=\tfrac14 y,
]
where the two binary evaluation modes E_a have opposite signs and A_a E_a=y. For the second front the extra depth contributes an input factor 1/2. With b the grandchild label,
[
  \eta_{b::a::\pi}=\tfrac14\eta_\pi+\tfrac12 E_a+E_{b\mid a}.
]
Summing first over b cancels the last terms, since E_(0|a)=-E_(1|a). Summing over a cancels the original ancestors and retains y. Hence
[
  BQ_2y=\tfrac18y.
]
These equalities refer to the full binary cut, not only to a projection onto y. They apply after translating the entire front and profile. In particular the three orthogonal components
[
  h_0=(I-Q_1)y,\qquad h_1=(Q_1-Q_2)y,\qquad h_2=Q_2y
]
have squared energy weights (3/4,1/8,1/8), and their B projections are those same coefficients times y.

## Exact transfer, word count, and fixed readout

Define D_i=I-2Q_i and E=|y><y|, with R_E=2E-I. The product
[
  T=D_1 R_E D_1 D_2
]
acts first by a sign flip on the intermediate band h_1, then by the shell reflection, then by a sign flip on h_1 and h_2. On input y, the successive spectral component coefficients are
[
  (1,-1,1) \longmapsto (1/2,5/2,1/2)
  \longmapsto (1/2,-5/2,-1/2).
]
Thus Ty=y/2-3Q_1y+2Q_2y has unit Response energy and BTy=0 exactly. Each D_i is the product of the actual ternary reflections of its front (the even number of factors cancels the exterior signs). R_E is the three-reflection binary-shell word of `p3de_binary_shell_word`. The exhibited count is 2+3+2+4=11 primitive reflections, with no identity or adjacent inverse padding; it is not a minimality assertion.

After translation into the fixed downstream spine region, P3 fixes Ty and P2 annihilates it at every later position. Further applications of the chosen repeated step UT give only exterior signs for the already-emitted packet. For a binary reference Haar mode supported in the other sibling subtree outside w, T acts only by a sign and P2=P3=I on the translated reference. Thus the fixed positive projection P3-P2 gives exactly 1 versus 0 on these two prepared modes. They can be chosen at different Haar depths. This is a sharp effect on a prepared code, not a simultaneous sharp readout of every level of the regional spectrum. Neither the translation nor the readout is counted as a letter of T.

## Stress test with the original adjacent root-child pair

The original root contrast x above w is not a silent reference for T. It is orthogonal to the span of h_0,h_1,h_2 (by the projected identities above), so T x=-D_2 x. The second front reached from x has one extra depth, giving Q_2 overlap 1/32 and
(BQ_2x=(1/32)\eta_\pi) up to orientation. The squared norm of eta_pi is a finite geometric sum S=1+1/4+... over the ancestors down to w, by the orthogonal Haar blocks. Consequently the downstream difference readout on the original x is
[
 \varepsilon=1/8-S/256\in[23/192,31/256].
]
The cross-effect between x and y is zero: T is unitary, P3 acts identically on the two outputs, and P2Ty=0. Thus the pulled-back detector on the original pair is diag(epsilon,1), not diag(0,1). With the old five-letter W as a pre-rotation, the effect is W* diag(epsilon,1) W; no silent-reference assumption is needed.

## Evidence and next obligation

The norm and output algebra were independently checked by 15,667 exact integer/rational assertions on the three orthogonal components and the finite ancestor sums. The global-carrier argument is the ancestry recursion above, rather than the finite checker. No new Lean target or production change is claimed. This is reversible controlled routing with fixed comparisons; it does not intrinsically select a gate, translation, detector, stochastic event law, or thermal dynamics. The productive follow-up is to remove the original root false positive by an exact word, or to certify a no-go for a specified gate family, and to test the initialized channel against arbitrary incoming states.
