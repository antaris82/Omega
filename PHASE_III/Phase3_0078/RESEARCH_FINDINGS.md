# 3.0078 — Concrete radial variational projection

## Host baseline

At host 3.0077, 29 declarations from 3.0076 were productively integrated and all nine from 3.0077 passed isolated kernel checks without a patch. Host CLEAN_VERIFY passed completely (68 links). The correct 3.0076 report was supplied again and preserved unchanged under HOST_EVIDENCE. ORIENT-GENESIS and Provenance Rev2 were unchanged in the mathematical delivery. No new local kernel test was performed.

## Mathematical findings and scope

Let q = omegaNoteArity (succ b) ≥ 2, r = 1/q, C be the negative incoming unit edge vector of the primitive cone, L the concrete G432 limit vector `p3bzRadialLimit`, and X_H = `p3bxRadialVector`. E denotes the energy pairing, with E(X)=E(X,X). The selected cone geometry is a reduction context in Ω, not a change to the primitive tree.

Coordinates stabilise on each fixed selected edge: L_in = −r, L_out(w,c) = r^(depth(w)+1)(1−r). The residual R = C−L satisfies the Kirchhoff balance at the initial node and every selected descendant. With N_v = −e_in + Σ_c e_c, this gives E(R,N_v)=0. A finite selected co-moving variation is by definition a list of weighted moves with selected centres and identical marking. Its gradient is the corresponding finite linear combination of existing normals. Consequently E(R,V)=0 for all such V, including non-radial variations. For Y supplied with an explicit strongly converging sequence of such moves, E(R,Y)=0. This is a named sequential closure, not a general choice function or a projection operator for arbitrary Y. L itself belongs to this closure because X_H has the concrete move list `omegaRadialMoves`.

From E(C)=1, E(R)=1−r (host-confirmed) and R ⟂ L, it follows that E(L)=r. From E(C−X_H)=1−r+r^(H+2) and R ⟂ (L−X_H), it follows that E(L−X_H)=r^(H+2). For any Y in the named closure, E(C−Y)=1−r+E(L−Y), with equality to the minimum exactly for Y=L. This characterises the projection of one concrete vector onto the selected variation class with named sequential closure, not the existence of a global T19 operator. The new proof chain remains a static Lean candidate.

Stage orthogonality holds for all moves at depth < H. At depth H the pairing of the stage residual with a single normal is −r^(H+1); a linear combination can nevertheless be orthogonal by cancellation of coefficients. The limit proof uses directly stabilised edge coordinates, not global summation by parts.

## Further obligations

A bilateral context must be defined on actual Ω carriers and support overlap must be proved; neither identical capacity values nor formal algebra alone suffice. Global T19, general Rev48, N6 literal k=0, B4, Sigma1, SequenceLifting and Fan remain open. The optimal weighted ancestor telescope remains a mathematical finding of 3.0077, not a new theorem in this round. The two degenerate annihilator statements remain marked accordingly. Cross-arity spanning is elementary linear algebra.

## Candidates and evidence

RadialProjection has four public candidates; RadialVariational has eleven. Reused sources include G338/G342/G348/G399/G429/G430/G432/G548/G553–559/G592/G593/G596, `p3bx_marked_pair_formula`, `p3f_pair_zero_of_strong_limit`, and `p3n_orthogonal_sum_energy`. The host must check actual signatures, rewrite steps and axioms. The original delivery records 1,980 exact rational model assertions, including non-radial variations and a finite boundary-stage countercheck; these are not universal kernel proofs. The previous 4,845 assertions were reproduced byte-identically.
