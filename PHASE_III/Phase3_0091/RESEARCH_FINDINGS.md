# Phase 3.0091 — H-CONTINUUM: comparison carriers and finite spectral bridge

## Evidence boundaries

Host evidence 3.0090 is retained unchanged. Actual kernel graph append N/T/V=48/661/1670, 50 exported theorem records and 229 binders. The 48 public declarations of Phase3_0089 are productive host-confirmed; ten Phase3_0090 declarations are isolated host-confirmed and have been added to the Lake source inventory without source modification. Their integrated build is pending. The 44 public candidates in seven Phase3_0091 modules and six separate classical candidates have not been elaborated here. No Lean/Lake executable is available in this environment. No kernel success is claimed. No new axioms or mathlib in the constructive candidates. The independent Python checks are finite rational checks only.

## CT-01 — actual common carrier

`GradientComparison` composes G749, G745, G593: named completion -> square-bounded gradient subtype, constructive injection, conditional surjection under LPO and ChoiceNN. The map is not a pulled-back norm: finite energy probes and the LUB of finite square sums are identified with existing energy. Pairing/linearity on the independent target still need explicit statements. `CONTINUUM_RESEARCH/TOP_DOWN/ClassicDischarge.lean` instantiates these hypotheses via core Classical, giving a noncomputable inverse; it is deliberately not a Lake target or a dependency of any constructive module. Its six declarations have their own axiom audit (allowed Classical.choice only in addition to the two constructive axioms). This is a relative classical existence argument, not constructive name extraction and not an independent proof of arbitrary Dedekind completeness.

## E1/E2 — exact errors and crossing

`AmbientSimplification` preserves the previously checked P3 lemma from the 3.0090 host logs and uses it to remove the redundant mask before P and B. `PairCertification` proves the candidate identity B(X,Y)-B(PX,PY)=B((I-P)X,(I-P)Y), and squared Cauchy–Schwarz bounds the error by the product of residual energies. Nonorthogonality is certified when B(PX,PY)^2 exceeds the product of residual energies. P must be the same orthogonal edge projector, with duplicate-free finite edge list. For actual rational approximants all arithmetic is rational; arbitrary real coordinates require their own error bounds. A zero-containing interval cannot certify orthogonality.

### General radial overlap (mathematical contract, not formalised)

For fixed duplicate-free child lists A,B with common origin, q=|A|>=2, r=|B|>=2, k=|A∩B|, assume the common incoming edge has coordinates -1/q and -1/r, and every outgoing edge in the selected homogeneous subtree at depth j>=1 has coordinates (q-1)/q^(j+1) and (r-1)/r^(j+1). The coordinate formula agrees with the existing canonical radial construction; extending that construction to arbitrary lists is not yet a theorem. Their overlap at depth j has k^j edges. Hence finite cross sum through N outgoing levels is C_N = 1/(qr) + (q-1)(r-1)/(qr) sum_{j=1}^N (k/(qr))^j. Its limit is C = 1/(qr)+(q-1)(r-1)k/[qr(qr-k)] and the exact tail C-C_N = [(q-1)(r-1)k/(qr(qr-k))]*(k/(qr))^N. At k=0 the tail is zero (including N=0 using x^0=1). At k=q<=r, C=1/r (existing p3cc_radial_nested_pair). All C positive including disjoint child lists, because incoming edge is shared. Different roots require a separate overlap formula. Remainder and full tail checked by independent enumeration of actual finite path sets. Trivial intersection and nonorthogonality are independent: neither proves the other.

### Potential coercivity (mathematical proof; no new Lean theorem)

For a finitely supported potential u on the q-ary forward tree, pin its external parent to 0, include the incoming edge and all outgoing edges to the zero exterior. Let M=sum u(v)^2, E=sum (u(v)-u(w))^2. Then E=(q+1)M-2 sum u(v)u(w), cross sum over internal parent-child edges. The rational identity 4a²+9b²-12ab=(2a-3b)² gives 6E>=(2q-3)M, q>=2: summing (2u(parent)-3u(child))² over oriented edges gives 4qM+9M-12 cross, including incoming and outgoing boundary edges. Thus finite-gradient Cauchy estimates transfer to potential estimates with constant 6/(2q-3). Boundary omission can invalidate the statement. q=1 excluded; not a sharp constant claim. To transfer to a completed sector one must prove density in the chosen gradient norm and compatibility of the pinned potentials and square-sum completion. The conjecture of trivial intersection for distinct label-list variation closures remains open; in particular square summability alone does not force all points of a common subtree to vanish without an appropriate off-sector condition and infinite side branches at each point.

## CT-04 — cylinder comparison

`CylinderComparison` uses recursive uniform finite averaging (not a new number carrier), with independently defined functional and comparison to G376. Equality of pairings, refinement and mass one. No countably additive measure, real-line topology or completed L² space has been constructed. For p prime identify chronological words with residues mod p^n, respecting reverse list convention of Lean. Finite uniform weights are the values of normalized Haar measure on these cosets; arbitrary q gives a product-cylinder model, not necessarily a p-adic field. A full measure identification needs a genuine target and density or extension proof.

## CT-06/E5 — spectral error and finite diagonal sums

`SpectralCut`: for q=b+1>=2, lambda_N=(q-1)q^N; monotonicity of lambda on offsets and nonnegative weighted sum bound lambda_N sum a_k <= sum lambda_(N+k) a_k. Single nonzero first omitted detail gives exact sharpness for the scalar bound. Combining with actual finite Haar norm decomposition gives ||f-H_N f||² <= E_spec(f)/lambda_N, with sharp finite mode. The combination to arbitrary completed f remains open. `SpectralTrace`: uses existing transverse difference basis ChildModule.tv and G449 block eigenlaw, constructs inverse on nonconstant coefficients, proves candidate balance and both inverse equations on p.fn []=0, reads inverse and squared inverse on actual contrast coordinates, and sums these diagonal values on enumerated modes. They equal the existing G690 scalar sums. Full basis spanning and coordinate-independent trace identification not yet formalised; use G446 and existing TransverseBasis, not a second spectral theory. In the independent finite matrix model directly invert A+J (J normalized mean projection), subtract J, compare actual matrix traces on the nonconstant sector. Results Tr(A_N^-1)=N and Tr(A_N^-2)=q/(q-1)^2*(1-q^-N). Rest q^(1-N)/(q-1)^2. Only for real part s>1 the spectral zeta series gives (q-1)^(1-s)/(1-q^(1-s)); not Riemann zeta or RH. The closed-operator domain and measure comparison remain open. Kozyrev's comparison on prime arity is a separate mathematical contract based on G693; no new external source validation in this round.

## Hurwitz

`HurwitzBounds` translates the existing kappa tail estimate to the actual partial sums of Phase3_0090. Bounds R <= Z-S <= 2R with R=1/[2(b+N+2)]. No general zeta object. Improved lower bound 1/(b+N+3) follows mathematically from integral/elementary telescoping comparison, not yet a candidate here.

## Next priorities

1. Host integrate Phase3_0090 unchanged; isolate 44 candidates. Validate external classical target separately. Retain all actual logs, not inferred proofs.
2. Prove common-edge overlap and general radial limit using fixed arbitrary label-list infrastructure; reuse common-cut certificate as a fallback for nonzero pair, not for zero pair.
3. Transfer coercivity to actual named variation completion, then prove or refute trivial intersection.
4. Extend finite cylinder pairing to a specified continuum carrier; derive actual operator domain and completed comparison; establish basis/trace invariance before general zeta.
5. Link existing information weights to the common orthogonal resolution. Do not equate loss of energy with Shannon entropy or Born frequencies. No physical or arity selection claim. FR-ARI-007 and Rev48/T19 obligations remain untouched.
