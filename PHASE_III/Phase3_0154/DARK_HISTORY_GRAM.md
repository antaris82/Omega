# Dark-history Gram criterion (3.0157)

Status: mathematical proof in a compatible real Hilbert realization; first-step native candidates are ports of Dot's isolated results, not locally elaborated. The general finite Gram inverse is not a new native operator implementation. The recovery gate remains NOT_READY.

## Assumptions

A is the given reversible autonomous response operation, not a law derived uniquely from Omega. For a finite set of distinct future record slots, the backward precursors u_i=A^{-n_i}m_{b_i} are orthonormal, as in the two-track history theorem. A record is a signed mode coefficient, not a stochastic event. P_L and P_R are the original regional orthogonal response projections. Take D to be the orthogonal projection onto their common kernel (I-P_L-P_R when the cuts are orthogonal). If initial record-bank darkness is additionally required, D must instead project onto the intersection with the orthogonal complement of the full bank. These two constraints must not be conflated. The Hilbert projection is not claimed to be a constructive executable native operator in the general case.

## Exact finite-history criterion

Let U send the standard coordinate vector i to u_i. Put V=DU and G=V*V=U*DU. Thus G=I-U*PU when P=I-D and 0<=G<=I. For x in ran D, U*x=V*x. A coefficient vector f is achievable exactly iff f lies in ran G. Indeed ker G=ker V, and ran V*=(ker V)^perp=ran G (the codomain of V* is finite-dimensional). If compatible, x0=V G^+ f satisfies V*x0=f and is in ran D. Any other solution differs by a vector orthogonal to ran V. Pythagoras proves the unique minimum E=f^T G^+f. The obstruction is precisely a nonzero combination of precursors that belongs entirely to the forbidden bright space. If G is singular, compatibility must be checked before computing an energy; the pseudoinverse alone does not establish feasibility.

For feasible f, set K=I-G. On every positive eigenspace of G, with eigenvalue g in (0,1], 1/g >= 1+(1-g), with equality only at g=1. Hence E>=||f||^2+||PUf||^2, reproducing and strengthening the additive visibility bound. The exact excess over this bound is the sum of f_i^2(1-g_i)^2/g_i in a G-eigenbasis.

For one chosen slot j and a list E of earlier slots required zero, let g=G_jj and h=G_Ej. Project v_j away from span(v_i:i in E). Its squared norm is s=g-h^T G_E^+h. The zero-prefix/target amplitude a is possible iff s>0 or a=0. For a != 0 the minimum energy is a^2/s. This is the Schur-complement condition even when G_E is singular (h is in ran G_E by the Gram construction). Including other slots in E excludes them as well. This gives a precise finite test for delayed exclusive records.

## Actual first-round consequence

Dot's first backward rows have P u_L=(2/3)e_L and P u_R=(2/3)e_R, up to fixed signs from the capture. The e_i are orthonormal in their respective cuts, and the original u_i are orthonormal. Therefore G=(5/9)I_2. The two dark rows v_i have squared norm 5/9 and pairwise zero inner product. Every pair of signed regional amplitudes (a,b) is achievable from a state dark at both original cuts, using x=(9/5)(a v_L+b v_R). Its unique minimum energy is (9/5)(a^2+b^2). For actual stored signed amplitudes use the known fixed capture signs. This statement does not assert that this minimizing preparation is also dark at every forward bank mode. That additional constraint requires the intersection projection above.

This produces both single-sided and simultaneous records from cut-dark states. For instance x=v_L+v_R is dark, E=10/9, and both regional amplitudes are 5/9. Each weight is 25/81. A unit signed amplitude in one slot requires 9/5 initial energy, rather than merely the older additive lower bound 13/9. In the 3-dimensional family of 3.0156, equality in the 5/9 capacity bound is exactly the plane a=0; in the general Hilbert-space proof equality is precisely the span of the two dark rows.

## Why arbitrary delay remains an actual Omega question

The identity A^d u_{b,d+1}=u_{b,1} proves visibility immediately before the final step, not at time zero. The first-step Gram and the shift laws alone do not decide the time-zero projected history Gram. A countermodel in an abstract bilateral shift space shows this explicitly. Take disjoint tracks e_{b,k}, k in Z, A e_{b,k}=e_{b,k+1}, m_b=e_{b,0}. Add auxiliary orthonormal vectors p_b,q_b outside both tracks, invariant under A. In model 1 the cut for b is the line spanned by (2 e_{b,-1}+2p_b+q_b)/3; in model 2 enlarge it by the closed span of e_{b,-n}, n>=2. Both have first visibility 4/9, the first projected Gram (5/9)I, bank-dark delayed unit precursors, and identical autonomous shift/readout. In model 1 all n>=2 unit precursors are initially cut-dark; in model 2 none are, and the corresponding nonzero records are impossible under initial cut-darkness. These are countermodels to an inference from the listed abstract facts, not Omega counterexamples. The real Omega cuts and actual 180-word must be evaluated.

## Next proof obligations

1. Native first-step dark rows and dual recording must pass the full guard, then close the first-round exact synthesis proof using existing bilinearity and orthogonality.
2. Evaluate the original cut projections on the genuine second and higher backward precursors of the 180-word. Include cross Gram entries, not only diagonal visibility.
3. For a specified horizon, prove the rank/compatibility condition and the Schur complement s; include forward-bank darkness only via the actual intersection, unless invariance/commutation has been established.
4. Even arbitrary history synthesis would not derive unique events or a probability law. Additional preparation constraints need independent justification. The 5/9 capacity does not imply thermalization or single-event selection.
