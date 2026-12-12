# Phase 3.0177 — Outlet geometry, information rank and persistent phase routing

## Evidence boundary

The host-patched 3.0176 source files are adopted exactly. Its five detached modules (48 named targets) are host checked, but not yet integrated in the canonical registry. Dot's `GenesisOutletReturnFree` is byte-identical to the supplied source and has 13 upstream isolated targets against patched 3.0175. The three new modules (26 named targets) are unelaborated candidates. No local Lean executable was available. All new native claims require host elaboration, axiom checks and integration. The frozen release registry remains at 2340 modules; the new host baseline in RECOVERY_EVIDENCE/HOST_0176/integration records 2342 modules. `prepare_0177.py` stages 2347 registered modules and checks the five-module delta against that actual host baseline. The host runner checks those five and then the four detached modules of this round. No canonical promotion is claimed.

## A. A single bilateral lane suffices for the matched rational packet

Let the named lateral transport S translate an orthonormal bilateral lane. Place the coefficients (3,2,1,1)/8 at ages -4 through -1. Their squared norm is 15/64, exactly the squared norm of the transverse hidden mode h in the binary-senary cell. The matched reflection swaps h with this packet. S^4 maps the packet to its first outgoing block and translates each block to the next. Distinct blocks have disjoint support and squared norm 15/64. This is a coarse transport schedule, not a derivation of a preferred microscopic time step. A four-component rational packet is not four independently excitable lanes.

`ffBlockExteriorSite` chooses the sibling of the regional root whose incoming index is its successor. Both original scattering cuts are contained in the regional cone. The existing disjoint-descendant-anchor result and buffer readout lemmas yield darkness of both buffer arms in both cuts. The response step fixes doubly dark modes, and lateral transport fixes the regional cut. `ffBlockExplicitGeometry` instantiates the fields of Dot's FFOutletGeometry; `ff_block_explicit_pair` and `ff_block_explicit_energy_split` specialize the conditional energy statements. Sibling and arity choices are explicit constructions, not uniquely distinguished by the geometry. The particular step is analytically invertible: two scattering reflections, a matched Householder reflection, and a fourth power of the existing invertible lateral transport. The native candidate does not establish a separate inverse theorem for the composite.

## B. A rank-one obstruction for the complete emission history

For P the regional projection and U=R_P R_D the binary-senary response step, A=PUP is self-adjoint: P R_P=P and R_P P=P imply A=P R_D P. The active regional mode eta satisfies A eta=c eta, c=-1/2. The emission functional ell is the existing coefficient ffOutsideInput, proportional to <eta,Px>. Consequently ell(Ax)=c ell(x). The concrete emitted packet has coefficient -2 ell(x). No independent input direction can be recovered by accumulating more emissions. For initially regional x the exterior after n rounds is

    Q T^n x = -2 ell(x) sum_{j=0}^{n-1} c^(n-1-j) o_j.

For n>=1 this map has rank one because ell(eta)=1 and the nonzero orthogonal blocks cannot cancel. For n=0 its rank is zero. For any two regional preparations with equal ell the entire exterior histories coincide, including for nonlinear readout functions of each exterior state. This is not a rank statement for arbitrary global initial states: a pre-existing exterior amplitude can add independent information. Nor is instantaneous rank one alone sufficient: with A swapping two input coordinates and C reading the first coordinate, C and CA recover two independent coordinates. The eigenfunctional identity is essential. The native candidate proves same-functional equality and its readout consequence, not a numerical rank type or a formal Hilbert-space dimension theorem. The rank interpretation is analytic.

## C. Explicit coherent phase-to-lane routing

Reuse GenesisParallelChannels, with two independently translated bilateral lanes in four distinct child cones of one arity-four site. Let f+ and f- be the two same-lane inlet packets with coefficients (1,+1) and (1,-1); let g+ be the (1,+1) packet on the other inlet. All have energy 2, and f+, f-, g+ are mutually orthogonal. Let v=f- - g+. The matched reflection H=I-(1/2)|v><v| preserves the pairing, fixes f+, and sends f- to g+. Parallel transport sends the two packets into their distinct outgoing cuts after two steps, then keeps them there. Thus for these prepared exterior inputs a fixed pair of regional cut projections distinguishes the two records exactly for all subsequent ages. This is an explicit coherent decoder, not a spontaneous splitting of the original rank-one regional emission and not a derivation of which preparation is physically realized. Its implementability by a bounded word of primitive sector reflections is open. The arity-four site is an example, not a fundamental choice. A general superposition alpha f+ + beta f- is routed linearly into both records, with energies 2 alpha^2 and 2 beta^2. No event selection follows.

## D. Beurling obstruction and complex structure

On a single unilateral shift of multiplicity one, two nonzero cyclic invariant subspaces cannot be orthogonal: by Beurling, they are theta_1 H^2 and theta_2 H^2, whose intersection contains theta_1 theta_2 H^2. Hence no fixed positive age-invariant effect perfectly distinguishes two nonzero states there. This is analytic only. On a bilateral unitary lane disjoint spectral supports give a counterexample. S^4 on a unilateral lane has multiplicity four (residue classes mod 4), but the reachable orbit of the fixed block packet alone has multiplicity one. The packet block construction does not contradict Beurling or overcome the rank-one emission obstruction.

A real rank-one Householder reflection cannot commute with any real complex structure J satisfying J^2=-I: commutation would make its one-dimensional negative eigenspace J-invariant, impossible over the reals. This analytic observation applies to the isolated decoder if J is defined on the same real carrier. It does not show that the full decoder-transport composite fails to commute with J. More generally, if both regional and exterior projections commute with J and T commutes with J, a nonzero rank-one emission C=QTP is impossible, since ran C is then J-invariant. These conditions must be established, not assumed, for the historical polar operator. No physical interpretation is asserted.

## E. Next proof obligations

1. Host elaborate GenesisOutletBlock, GenesisOutletInformationRank and GenesisPhaseRouting, applying the 0176 checklist. Retain the original failed logs, if any, and patch without weakening statements.
2. Check exact sibling-cone instantiation, packet norm, matched reciprocal, and the explicit geometry pair identity. Prove native inverse and block Gram law as reusable lemmas.
3. Test whether the actual primitive global dynamics admits two independent emission functionals, e.g. two active regional modes with disjoint output or nonproportional time signatures. Changing the decoder or assuming an independent source is not a solution to this question.
4. Determine whether the coherent decoder belongs to the actual primitive-generated algebra, and whether preparation, decoder and readout can be selected without extra external choices.
5. Keep separate the mathematically exact persistent records, the open emergence of a single exclusive event, and the open derivation of detection rates. No probability postulate is added.

## Reproducible model checks

`ANALYTIC_EVIDENCE/exact_countercheck.py` is an independent exact-rational coordinate model of the two-plane scattering, matched packet swap, fourth-power transport and four-coordinate decoder. It tests algebra and energy balances, not the existence of the native Omega geometry. The log records executed checks. No numeric test substitutes for a universal proof or a Lean kernel test.
