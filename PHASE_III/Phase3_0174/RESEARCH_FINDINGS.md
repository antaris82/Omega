# Phase 3.0174 — Oriented history aggregation and coherent exterior memory

## Evidence and gate

The original 3.0173 archive and the five files in the line-preserving Claude host patch were verified against the supplied archive digests, original file bytes, patched bytes and patched manifest. The subsequent provenance-text edit is explicitly requested in the host review; the patched Lean source is unchanged. The actual 3.0173 integration export contains 14 modules, 146 public targets, 247 theorem/binder records and 225/2795/7180 new N/T/V graph rows, with no new node overlaps. Registered inventory: 2330 modules; public targets 5756. The 19 patched 3.0173 delta targets have actual source/log bindings. All of these are host evidence, not a local kernel run. The next host runner integrates the three 0173 modules, then checks the 64 targets in seven 0174 modules.

The Dot orientation (13), relaxation (14), exterior return (16), and paired entry (12) logs list 55 endpoints in their original contexts. The first, second, and paired sources match their detached source hashes. The exterior-return log supplies the 16 matching names and axiom lists but no source digest or build header; its accompanying report states the baseline and build. Therefore source-to-log cryptographic provenance is incomplete for that module, and a fresh host check is required. The paired source was recovered from the personal Library and matches its audit hash. Two duplicate public statements (ff_lateral_limit_pair, ff_lateral_limit_off_bank) are already available from the patched 0173 module; their new definitions and audit directives are omitted, and the remaining proof bodies are unchanged. The newer obstruction source is retained as a recheck, not as a second public module. Original evidence is retained separately. The eleven new local candidate targets in GenesisLocalComplexCut, GenesisOrientedAdjacency and GenesisParallelCommutation have not been elaborated locally. No Lean executable is available here. The full mathematical results below are analytic on a compatible real Hilbert realization unless explicitly identified as existing kernel content. Canonical promotion remains NOT_READY.

## 1. Orientation: a commutator of executed retained-center histories

Reuse HistoryDuality, G136OmegaMarkedRBridge, G142OmegaHistoricalSkewChart, G154HistoryHaarProgress, G592HaarEdgeCoordinatePair and GenesisDtNOrientation. On a common labelled retained-center star, let r_i denote the response matrix for the single selected child i. It is the rank-one matrix u_i u_i^T where u_i = e_leaf_i - e_center, in the chart's ordinary coordinate pairing. For different children u_i^T u_j=1. The marked historical commutator [r_i+r_j,r_i]=[r_j,r_i] pulls back to the alternating form on the two actual edge drops. Its representative on the named energy carrier is J_ij=e_j e_i^* - e_i e_j^*, with e_i=r163EdgeUnit at the actual outgoing edge. This is a representation of a pulled-back alternating form, not the commutator of the two orthogonal unit-edge projections (those commute). The sign reverses with history order and survives rebase. Separate center elimination can leave unequal symmetric commuting answers. Consequently inequality alone is insufficient; the retained-center common chart and marked order are essential.

The exact local arrow J_ij e_j=-e_i disagrees with J_jk e_j=e_k. All local J's cannot simultaneously be restrictions of a common operator. This obstruction does not rule out a derived collective operator whose local compressions or terms are the historical wedges.

## 2. A global orientation without disjoint matching (new analytic construction)

### Carrier and aggregation choice

The actual primitive edge carrier is OmegaNode TreeN.zero x TreeN (G0bEnergyDomain). Each node has all child labels, including the longitudinal zero label at a spine node. G592 gives unit and cross-orthogonal edge witnesses; p3bc_finite_density and p3bc_named_density in Phase3_0053.FiniteDensity give finite edge-packet density and a named dyadic approximation. Thus in the compatible completed real Hilbert realization the edge units form an orthonormal basis. This uses the full edge carrier, not a finite-arity sector or an assumed physical spacetime. It is not a new native number carrier.

Take the ordered prefixes R_n=sum_(i<n) r_i on a common retained-center chart, enlarging the chart consistently. The increment R_(n+1)-R_n=r_n is the single added edge. Commuting consecutive increments gives [r_(n+1),r_n], exactly the two-stage marked wedge of Dot. This motivates using every adjacent pair once instead of a matching. The use of consecutive increments rather than every pair is an explicit aggregation choice; the inherited order supplies adjacency and sign, but Genesis has not uniquely forced this choice.

The equally weighted sum over *all* increasing pairs at one vertex is not uniformly bounded: on the first n labels its action on the all-ones vector has coefficients 2j-(n-1), j=0,...,n-1. Its squared output/input ratio is (n^2-1)/3. In particular the unweighted accumulation of all ordered prefix commutators (each newly included edge interacts with all older ones) cannot have a bounded operator limit. This does not exclude other weighted or unbounded constructions.

Instead sum all adjacent wedges. For each vertex v write e_(v,n) for its outgoing unit edges and define on their finite span

    K e_(v,0)=e_(v,1),
    K e_(v,n)=e_(v,n+1)-e_(v,n-1), n>=1.

Equivalently K=S-S*, S e_(v,n)=e_(v,n+1). The shift is unilateral in the child-label coordinate, not the existing longitudinal transport on nodes. S is an isometry, so K is bounded skew-adjoint with ||K||<=2. Finite sums over adjacent wedges along arbitrary finite edge sets agree on every finite packet once the packet's incident adjacent wedges are included. Their uniform norm bound is also <=2: on each node the forward weighted shift of a selected edge subset has norm <=1. Density extends the operator uniquely and yields a strong limit. The limit is independent of exhaustion provided every edge is eventually included. The finite packet maps and base-pin intertwiners are native ingredients; the full global extension is not yet a Lean theorem.

### Injectivity and dense range

Kx=0 implies x_(v,1)=0 and x_(v,n+1)=x_(v,n-1) for every n>=1. All odd coordinates vanish; all even coordinates at a fixed v are equal, and square summability forces their common value to vanish. Thus ker K=0. Since K*=-K, range K is dense. There is no positive lower bound: w_M=sum_(j=0)^(M-1) e_(v,2j) has ||w_M||^2=M and Kw_M=e_(v,2M-1), squared norm one. This gaplessness is *not* an obstacle to the bounded polar factor, but it excludes a bounded inverse of K.

Dense range also has explicit rational witnesses (no existential selection of approximants). For every l>=0,

    K sum_(j=0)^l e_(v,2j) = e_(v,2l+1),
    v_(l,M) = -(1/M) sum_(j=1)^M sum_(k=0)^(j-1) e_(v,2l+2k+1),
    K v_(l,M) = e_(v,2l) - (1/M) sum_(j=1)^M e_(v,2l+2j).

The latter squared error is 1/M. By linear combination these give explicit approximate preimages for every finite packet. Together with the named finite density this is a constructive route to approximating arbitrary states by range vectors.

### Polar factor and polynomial construction

Put A=K/2, T=-A^2=A*A (0<=T<=I). Since ker K=0, the polar factor is an orthogonal skew operator on the full compatible Hilbert realization:

    J=K(-K^2)^(-1/2) (polar factor, not a product of two everywhere bounded operators),
    J*=-J, J*J=I, J^2=-I.

It is uniquely specified by this polar construction for the chosen K; changing all history orientations changes K and J to their negatives. It does not glue every J_ij as a restriction, does not commute with the entire primitive algebra, and does not have a demonstrated finite primitive synthesis. The adjacent matching quarter-turn J_match is different: K J_match e_(v,0)=e_(v,2)-e_(v,0), whereas J_match K e_(v,0)=-e_(v,0). The polar J commutes with K, so it cannot be this matching operator.

A rational polynomial regularization avoids invoking an unbounded inverse as an algorithm:

    c_n=binom(2n,n)/4^n,  c_0=1, c_(n+1)=c_n(2n+1)/(2n+2),
    J_N=A sum_(n=0)^N c_n (I-T)^n.

For spectral t in [0,1] of |A|, t sum c_n(1-t^2)^n is in [0,1] and tends to 1 for t>0. Hence ||J_N||<=1 and J_N -> J strongly by spectral calculus, with no norm convergence (zero is an accumulation point of the positive spectrum and the finite polynomial scalar multiplier tends to zero there). The nonnegative coefficients decrease, so for t>0 the scalar error is <=(1-t^2)^(N+1): c_(N+1+j)<=c_j and sum c_j(1-t^2)^j=1/t. Consequently

    ||(J-J_N)K|| <= 2/sqrt(2N+3).

Indeed max_(0<=t<=1) t(1-t^2)^(N+1) occurs at t^2=1/(2N+3); the remaining factor is <=1. The same bound holds for J_M-J_N for M>=N. For any approximate range vector Kw, triangle inequality gives

    ||(J_M-J_N)x|| <= 2||x-Kw|| + 2||w||/sqrt(2N+3).

Explicit range witnesses and p3bc_named_density give statewise dyadic choices of w,N; no uniform inverse or uniform spectral gap is assumed. The coefficient recurrence can use native numbers and rationals. This is a constructive *specification*: proving polynomial contraction/estimates and implementing the actual named limit in Lean remain tasks, not accomplished kernel proofs. Classical spectral calculus is used only in the analytic proof of these inequalities. In the complete Hilbert realization the polar factor is already an analytic global J, not merely a local two-plane structure. Its geometric/operational availability remains open.

G708 r185Expr_real_eigenline says every finite expression in the sector-projection algebra has an actual unit edge real eigenline. For any orthogonal global J with J^2=-I, J e is perpendicular to e, so ||(J-F)e||^2=1+s^2>=1 on an eigenline Fe=se. Thus dist(J, norm closure of this finite sector-expression algebra)=1 (zero provides the upper bound). This is a new analytic consequence of the existing native eigenline theorem, restricted to that algebra, not all transport or historical operations. The strong construction above is not a proof of strong membership in the original sector algebra; its finite history operators must first be admitted or represented. Keep the closure choice separate from derived existence.

## 3. Synchronized channel structure and odd-rank readout obstruction

The external paired-entry audit confirms the exact grouped rank-two entry, quarter-turn intertwining at entry and retained signed coefficients at every age on actual lateral channels. The two duplicate helper theorems are reused from the patched 0173 host source. GenesisParallelCommutation adds a native candidate: mutual fixation of inverse banks implies (L1-I)(L2-I)=0=(L2-I)(L1-I). For the actual paired site the foreign cut lemmas yield the needed fixed modes. The full strong named J across those channels is still open, distinct from the edge-polar construction above. Four-channel quaternionic options should reuse G647's two su(2) factors; no selection is inferred.

The local no-cut obstruction needs J(J o_0)=-o_0 only at the first output mode, not on all H. New wrappers expose actual X/Y readout and unit statements and avoid lambda-valued rewrite patterns. The new local candidate compares the same active-space square condition as the positive test.

New analytic strengthening of the reviewer odd-rank conjecture: for *any bounded real linear* A with A^2=-I, orthogonal or not, and any orthogonal projection P of finite odd rank, ||[A,P]||>=1. Write B=PAP on ran P, C=QAP, E=PAQ. B is a real odd-dimensional matrix, hence has a real eigenvalue a and a real unit eigenvector v. The top block of A^2=-I gives E C v=-(1+a^2)v. Therefore ||E|| ||C||>=1+a^2 and the norm of the off-diagonal commutator, max(||E||,||C||), is >=1. This covers the previously numerical case without assuming orthogonality. For orthogonal A, the upper bound one follows from ||AP-PA||=||P-A*PA||<=1. Thus equality holds for all orthogonal complex structures; in larger dimension orthogonality is not necessary for equality. Counterexample A=diag(J0, [[0,-2],[1/2,0]]) with P the first coordinate line. A^2=-I, A is nonorthogonal, yet the commutator norm is exactly 1. The review's uniqueness-of-minimizers assertion is valid on the two-dimensional active plane, not in this unrestricted form.

## 4. Exterior memory and thermalization: exact relation to the skew orientation

Use the actual binary/senary projections P,Q of GenesisHaarExteriorReturn. U=(2P-I)(2Q-I), not a resetting channel or a physical clock. The antisymmetric part is

    U-U*=4[P,Q].

On the active two-plane E=span(eta,h), lambda=1/4, h=Q eta-eta/4, eta=e_root/2+e_child. Dot's exact native arrows are U eta=-eta/2-2h, U h=3eta/8-h/2, and U^3 eta=eta. Thus on E, with J_env=(4/sqrt(3))[P,Q],

    J_env^2=-I_E, U|_E=-(1/2)I_E+(sqrt(3)/2) J_env.

Changing the order of the two reflections reverses the skew generator and hence the local orientation. This is a response-projection commutator, not automatically identical to the retained-center DtN history operator. The two different constructions have a common antisymmetry under order reversal, not yet a proven equality of their active planes or complex structures.

For arbitrary two orthogonal projections on a real Hilbert space, write R=I-P, M=PQP on ran P, A=PUP=2M-I_P, C=RUP=-2RQP, B=PUR=2PQR=-C*, D=RUR=I_R-2RQR. The projection identity Q^2=Q gives DC=CA, and BC=-4M(I_P-M). Eliminating the exterior exactly gives the memory kernel

    K_n=B D^n C=-4 M(I_P-M)(2M-I_P)^n.

Dot's actual one-line kernel -3/4*(-1/2)^n times the middle projector is the special case lambda=1/4 (zero and unit angle components vanish). No measurement or reset takes place at each multiplication; this is algebraic elimination of a retained state. Decay of individual memory coefficients need not entail decay of the complete trajectory. The exact regional active recurrence is r_(t+2)+r_(t+1)+r_t=0; the two preparations on the same orbit have equal invariants and recur with different regional energies. The earlier involutive five-reflection word also has equal squared transition coefficients without population relaxation. No effective rates, energies in a physical Hamiltonian, temperature, or probability distribution are derived by these tests.

A stronger exact conclusion for this actual two-reflection word follows analytically. The rank-one cross block C has image span h and initial direction span eta. E reduces U and P. E-perp also reduces U and P; on it C and B vanish, so U is block diagonal with self-adjoint diagonal blocks. As a unitary it therefore squares to identity on E-perp. On E it cubes to identity. Hence U^6=I on the full compatible Hilbert realization. Every fixed continuous readout is periodic, and a limiting readout can exist only if its orbit values are already constant. The whole-carrier identity, as opposed to U^3 eta=eta and the actual rank-one kernel, is not yet a native kernel theorem.

## 5. Stronger finite-reflection relaxation obstruction (analytic theorem)

Let P_1,...,P_m be orthogonal projections on a real Hilbert space with every [P_i,P_j] finite rank. Let F=sum_(i,j) ran[P_i,P_j] and W=span{P_1^eps1 ... P_m^epsm f : eps_i in {0,1}, f in F}. W is finite-dimensional (dim W<=2^m dim F). All words in the P_i map F into W. Proof by induction on word length: bubble-sort a word into ordered form; swapping adjacent out-of-order terms changes the value by a prefix times [P_i,P_j] times a suffix applied to f. The commutator output belongs to F and the prefix is strictly shorter, so its contribution belongs to W by induction. After sorting, idempotence removes repeats and the main term lies in W. Hence W is invariant under every P_i; by self-adjointness W-perp is also invariant. All commutators vanish on W-perp, since their range lies in F subset W. On W-perp the projectors commute, so any finite product U of their reflections has U^2=I there. On W, U is a finite-dimensional orthogonal map. Finite-dimensional orthogonal powers recur arbitrarily close to identity along arbitrarily large even integers (compactness of the orthogonal group, or simultaneous approximation of the finitely many eigenangles). Thus U^{n_j}->I in operator norm for some n_j->infinity on the full carrier. For each initial x and any continuous readout f, a convergent sequence f(U^n x) must be constant, since f(U^{n_j+k}x)->f(U^k x) for every fixed k. This theorem concerns a fixed finite set of projections and one repeated reflection word; it is not a prohibition for arbitrary Omega dynamics or for words containing shifts, an unbounded sequence of new cuts, or admitted infinite strong-limit operations. The quantitative return kernel, the R249 wedge theorem and disjoint/nested projector lemmas supply examples of finite-rank pair commutators. The all-configuration rank classification remains open natively, and is now directly relevant to the scope of this theorem. No unsupported claim that every Omega primitive word satisfies its hypotheses is made.

The new result identifies a concrete next thermalization test: a response operation must escape the finite-dimensional interacting support or the fixed-word hypothesis. Use the existing lateral shift as a controlled comparison only after explicitly admitting its strong closure and verifying the cross-sector coupling. Track signed memory kernels and resolved populations with the same operation and no reset; only if local asymptotics exist and independently derived effective rates satisfy balance at distinct gaps does a temperature test become relevant. A vanishing autocorrelation or scalar norm is not by itself thermal equilibrium. Signal and stored record are still not independent apparatus factors. No amplification, DRP or single event is derived.

## Native and global open obligations

Native global polar J via signed edge packets, operator polynomial bounds and named limits; actual whole-carrier two-reflection period; full finite-rank commutator classification and finite-word theorem; paired strong J and admissible algebra; physical operation closure; independent preparation/trigger and apparatus; global gradient bridge, rank-four classification, 16 escape-probe pairings, right-cone induction, self-energy slope. The finite-rank retention bound from 0173 is independently confirmed by the host. The new historical orientation and exterior-memory branches connect to the existing mathematical thread dependency structure; only actual exported kernel T/V edges enter the productive overlay. The frozen historical main-thread graph retains its original scope; its registry binding is refreshed, not a new canonical graph promotion.
