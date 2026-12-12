# Local inlet ambiguity, exact capture effects and retention — 3.0171

## Evidence and scope

Host 3.0170 is green only with the supplied Claude proof patch. The patched composition source is preserved byte for byte. Its 18 isolated public targets are not yet integrated; the 27 targets from 3.0169 are integrated and their actual graph and premise exports are merged. Dot's alternate composition file is retained as documentary evidence. Its four additional public gate laws are extracted without changing their proof bodies to `GenesisJointGateLaws`, importing the host-patched module; this relocation has not been kernel-checked. `GenesisPointerRetention` and `GenesisJointDelayedInlet` are copied verbatim; their detached external logs record four and fourteen targets respectively. The six new `GenesisLocalInlet` targets are unelaborated. No local Lean executable is available.

The infinite assertions below use the compatible real Hilbert realization of the existing named Response, including exact orthogonal relative layers, bilateral transport, and boundedness of the dyad gates. They do not prove the realization, native infinite sums, primitive word synthesis, physical time, probabilities, or event selection.

## Local mimic versus a label-resolved readout

Use K_j=P_j-P_(j+1), the actual relative layer projections along a chosen spine, with j relative to the selected anchor. For the actual defect family d_i in K_0, put d_(i,j)=U^j d_i, for all integer j. These are unit vectors, orthogonal across layers and across distinct defect labels. References: `p3ar_relative_kernel`, `p3ao_layers_disjoint`, `p3ao_layer_transport`, `p3jd_defect_unit`, `p3jd_defect_orthogonal`, `ff_joint_defect_gram`. Nested-cut geometry supplies disjointness for arbitrary distinct layers, not just adjacent ones. The fixed gate V=V_m V_n exchanges d_(i,0) and d_(i,1) for i in {n,m}, with n != m, and fixes the orthogonal complement of those four lines. Let W=U^2 V. Gate isometry and exchange/pass relations are from `ff_joint_gate_pair`, `ff_joint_gate_select`, `ff_joint_gate_pass`; the gate is an algebraically constructed operator, not a certified primitive word.

The genuine input x=d_(n,0) and nuisance y=d_(a,1), a not in {n,m}, are orthogonal unit inputs both in P_0. Both are initially K_3-dark. W x=d_(n,3), W y=d_(a,3), and thereafter W^k x=d_(n,2k+1), W^k y=d_(a,2k+1) for k>=1, by the already derived deep-sector transport (Dot `ff_joint_deep_iter_transport`). Thus every coarse layer-energy observation after the write is identical, as is the K_3 readout at initial age zero. Full P_0-vector histories are not identical, and the initial K_0/K_1 energies distinguish them. This is a local-parent-sector nuisance, not a nuisance in the stricter initial K_0 ready class. The nuisance label is chosen to be outside the selected pair, independently of its later coarse readout. A stricter preparation class K_0 removes this particular counterexample; it is not an intrinsic admissibility rule. In K_0, even the two selected labels have the same total coarse pointer energy; the label-resolved pointer is necessary for distinguishing them. More precisely the first-hit coarse capture projection is

    W* K_3 W = V* K_1 V
              = K_1 - E_(n,1) - E_(m,1) + E_(n,0) + E_(m,0).

Consequently for every initial x in the stricter ready layer K_0, ||K_3 W x||^2 = |<d_n,x>|^2 + |<d_m,x>|^2. An unselected nuisance orthogonal to both selected lines cannot imitate a nonzero first hit in this stricter class. The coarse effect is exactly a rank-two projection on that class, not an arbitrary threshold. With one chosen label, an orthogonal local nuisance cannot imitate its rank-one effect even if the nuisance contains other ready-layer components. This does not select the ready layer or the two labels intrinsically.

## Exact capture identity and a no-mimic criterion

For a selected label i let R_i be the orthogonal projection onto the closed span of d_(i,2k+1) for k>=1. Let E_(i,j) be the unit-line projection onto d_(i,j). All these are orthogonal where the indices differ. W is invertible. For each k>=1, W^* d_(i,2k+1)=V^* d_(i,2k-1). For k=1 this is d_(i,0); for k>=2 it is d_(i,2k-1). Thus on the full realization

    W* R_i W = R_i + E_(i,0).

The inverse images of d_(i,0) are d_(i,-2), d_(i,-4), ...: backward transport places the vector outside the gate's support. Induction therefore gives the exact positive operator identity

    (W*)^t R_i W^t = R_i + sum_(j=0)^(t-1) E_(i,-2j),    t>=1.

This statement includes all inputs, not merely selected coordinate basis states. It is an increasing family of effects, still orthogonal projections. If P_0 x=x, the terms with j>=1 vanish by nesting/disjointness; hence

    ||R_i W^t x||^2 = ||R_i x||^2 + |<d_(i,0),x>|^2, t>=1.

For an initially R_i-dark, unit, locally supported input, perfect capture in label i is equivalent to x lying on the real unit ray +/- d_(i,0) (global sign is not distinguished by quadratic reads). An orthogonal nuisance in that class cannot imitate the selected record at any later age. For a normalized nuisance with initial R_i energy <=delta and |<d_(i,0),x>|<=a, all later label readouts are <=delta+a^2. The exact complete regional readout is not being replaced by this scalar. The infinite parity projection is a designed, fixed, unbounded-in-depth readout, not shown to be operationally accessible to a finite detector.

For the first-hit rank-one line there is already a finite native candidate: `ff_joint_selected_line_pullback` states <U^2 d_(i,1),W x>=<d_(i,0),x> using the common gate and transport isometries. `ff_joint_local_nuisance_label_dark` specializes it to any pointer-layer preparation. These are statements on the actual named carrier, not about a new coordinate model. The six native targets also establish the local support, initial K_3 darkness, passing output and full K_3 capture of the nuisance.

## Retention with finite rank

Dot's lag theorem gives |<U^i x,U^(i+d) x>|^2 <= epsilon_d for an initially dark unit vector and leakage epsilon_d=||(I-P)U^d x||^2. For rank r of P and N ages, his Hilbert-Schmidt estimate is

    (sum_(k=1)^N ||P U^k x||^2)^2 <= r [N + 2 sum_(d=1)^(N-1) (N-d) epsilon_d].

If all these ages have leakage <=epsilon, then N(1-epsilon)^2 <= r[1+(N-1)epsilon]. Whenever (1-epsilon)^2>r epsilon,

    N <= r(1-epsilon)/[(1-epsilon)^2-r epsilon].

For epsilon=0 this gives N<=r, not merely an energy-budget heuristic. The result requires a fixed finite-rank pointer, a dark initial unit vector and the same isometry. Dot's long-run r/(r+1) bound for a reversible step is correct: the spectral atoms of the initial state give mutually orthogonal unit vectors e_j, a_j=||E_j x||^2, b_j=||P e_j||^2. Dark x implies a_j+b_j<=1 (project onto the orthogonal direct sum of span{x} and ran P). The average finite-rank read is sum a_j b_j by the spectral Fourier Cesaro argument. Since (r+1)^2 a_j b_j <= (r^2 a_j+b_j)(a_j+b_j) <= r^2 a_j+b_j, summing proves the ceiling. For r=0 it is trivial. The (r+1)-cycle saturates it in a comparison model, not an actual Omega optimum. An infinite-rank pointer can evade the rank obstruction; it need not be nonlocal in depth in every possible model. The current W transports the entire local parent sector into P_(2t) at age t, so every fixed finite collection of layers is eventually dark for *every* initially local input. Thus this W specifically cannot leave a stationary finite-depth record. No dynamical-noise robustness is asserted; previous bounds apply to initial-state error under the same isometry. The two-dimensional layer factor in 3.0170 lacks a growing apparatus microstate resource, but two distinct macroscopic outcomes by themselves impose no such restriction: a two-outcome readout can also describe a large apparatus. The finite-rank bound concerns the rank of the actual readout projection and the repeated common isometry, not merely the number of labels.

## Which algebras actually define composition?

On K_0 (+) K_1, identify (a,b) with a+Ub using the native transport and its matrix units E_ij. The commutant of the layer matrix units consists precisely of diag(H,H): commute with E_00 and E_11 to eliminate the off-diagonal blocks, then with E_10 to equate the diagonal blocks. Conversely the commutant of all diag(H,H) for H in B(K) consists of scalar blocks (commutation with every rank-one projection forces a scalar), hence the layer algebra. The finite actual defect matrix units from `JointResponseMatrixBank` generate these two mutual factors on the finite selected defect block, with identity compressed to that block. This is a mathematical algebra-induced factorization, not a physical accessibility proof. Any internal orthogonal S induces diag(S,S), which preserves every layer matrix unit and can exchange selected and unselected defect labels. Therefore the layer algebra and transport identification alone do not pick the trigger label. The additional internal matrix units use specific native geometric words; it is open which of these operations are intrinsically available to a separated apparatus. The nonseparable state of 3.0170 is relative to the U-induced factorization, and a different identification of the second layer can make it a product. No universal exclusion of other compositions follows. The previous report's spectral multiplicity factorization remains conditional on flag-preserving unitary swaps, longitudinal covariance/transitivity and Haar totality on spine regions.

## Status and next obligations

The new capture identity is a useful exact calibration law for a designed gate, not a DRP rate: finite energy supplies a finite total squared amplitude across the orthogonal inlets. No stationary source, endogenous choice of labels, independent signal exit with a retained apparatus, or primitive gate synthesis is provided. A finite-rank pointer cannot remain perfectly bright forever after a dark start; a fixed infinite-rank pointer need not contradict that obstruction. A new search should derive a regional operation class and factor algebras from the geometry rather than declare all matrix dyads operationally available. The gradient bridge, native rank-four classification, escape matrix, right-cone induction, and zero-shift inverse second moment remain open. The independently reviewed flag bound stays 144; the sharper 70 remains an analytic claim. Exact tests in the included script check the coordinate consequences of the existing orthogonal layer relations, not a full independent Omega evaluator or a kernel proof.
