# Sharp adjacent Haar readout by a finite Response word

## Result and scope

On the original energy-orthonormal binary root/child pair (x,y) of Phase 3.0138, one word of 22 actual regional reflections fixes x exactly and maps y entirely out of every enclosing binary spine cut. Its output remains in the same seven-ary side macro. After the existing geometric transport, two fixed nested spine cuts of arities 2 and 7 therefore read 0 for x and 1 for y, for every positive step. This removes the earlier root false positive without using a disjoint reference, arbitrary compact router or strong-sum observable.

## Actual mixed-arity channels

At the two binary children of the root of y, sum the two disjoint f-ary projectors to obtain Q_f. This is a finite sum; reflections about this union are implemented below. For f in (3,4,5,7) these are nested because the marks coincide and the arities increase. Let B be any enclosing binary spine cut reaching the macro. At the anchor of B, rebase y as the R249 block at address pi. The two opposite leading amplitudes A_a cancel the common ancestor part in
[
  BQ_f y=C_f\sum_{a=0,1} A_a(\tfrac12\eta_\pi+E_a),
  \qquad C_f=\frac{f-2}{4(f-1)},
]
by `r249_ancestor_action` and `r249_eta_cons`. The two evaluation modes satisfy A_a E_a=y. Thus BQ_f y=lambda_f y with lambda_f=(f-2)/(2(f-1)). The same relation holds for the binary macro cut at its own anchor. Since Q_f is a projection and By=y, these numbers are also its exact overlap energies:
[
  (\lambda_3,\lambda_4,\lambda_5,\lambda_7)=(1/4,1/3,3/8,5/12).
]
The five orthogonal components of y along the nested chain Q3,Q4,Q5,Q7,I have squared weights (6,2,1,1,14)/24. Call these y_0,...,y_4 in that order. On their linear span B is exactly the projection onto y, and x is perpendicular to every one of them.

## Two selective reflections and their actual word

Write D_f=I-2Q_f. Set D_A=D_3 D_4 D_5 D_7 and D_B=D_5. D_A flips precisely the Q4-Q3 and Q7-Q5 components; D_B flips all three components in Q5. With a=D_A y and b=D_B y, exact weighted coordinates give
[
  \langle y,a\rangle=3/4,\qquad \langle y,b\rangle=1/4,
  \qquad \langle a,b\rangle=1/3.
]
Let R_y=2|y><y|-I. Use the existing three-letter binary shell word for R_y (`p3de_binary_shell_word`). The composite
[
  T=(D_B R_y D_B)(D_A R_y D_A)
]
is the product of reflections onto b and a. Each gives -x on the original ancestor x, hence Tx=x. On y, the first gives (3/2)a-y, whose b pairing is 1/4. The second gives
[
  Ty=\tfrac12 b-\tfrac32 a+y
     =-y_0+2y_1-y_2+3y_3
     =-3Q_3y+3Q_4y-4Q_5y+3Q_7y.
]
Its B projection is exactly zero and its squared energy is one. It has no exterior Q7 component. On the orthogonal complement of span(a,b), T is the identity.

Each D_f is the product of the two individual primitive reflections at the corresponding child anchors; the two exterior signs cancel. Because the D_f commute and square to I, the central factor D_B D_A simplifies to D_3 D_4 D_7. The exhibited word therefore has **2+3+6+3+8=22** elementary reflections. The cancelled pair is not counted, and the remaining generator word has no adjacent inverse pairs. This is not a minimality assertion.

## Fixed readout, phase contrast and limitations

After the existing forward U takes the state past the fixed downstream anchor, P7 fixes both outputs and P2 fixes x while annihilating the routed output. These statements keep holding under forward translation by the same R249 calculation at the downstream anchor. In the repeated evolution U T, the same finite gate acts trivially on these already emitted macros. The fixed positive projection P7-P2 has pullback |y><y| on the prepared span(x,y), exactly. The result uses one fixed pair of primitive cuts; it is not a moving readout.

Prefix the known W=[[-3,4],[4,3]]/5 if one wants to resolve the actual mixed-depth interaction: on x it writes a persistent weight 16/25, and on the two equal-population phases (x+y)/sqrt(2) and (x-y)/sqrt(2) it writes 49/50 and 1/50, respectively. Their incoherent mixture gives 1/2. This is phase-to-weight conversion with no residual false positive on the original reference. It is not loss of phase information, a physical click, a selection of arity, or a mechanism holding amplitude at the gate. The transport U remains a separately chosen geometric operation.

Named source dependencies: R249/AncestorInvariance, R249 general profile energy, R252/ RebaseSupport, Phase3_0133/BoxWrite and ThresholdReach, Phase3_0104/RecordReturn. The two reflections and weights were independently checked with 1340 exact integer/rational assertions. The carrier and support statements are analytic deductions using existing identities, not new Lean declarations. The project mainline now has a separate initialized relaxation model using a constructive holding rotation; proving a finite primitive realization of that holding step remains a distinct question.
