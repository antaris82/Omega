# Confirmed bridge interfaces — Phase 3.0083

Status: mathematical interface review, no new Lean declarations and no new kernel edges. The original FullProject remains the pending host input. The first corpus review and its independent review are retained verbatim as evidence, with the corrections below. All current editorial text is English.

## Evidence and status

The independent corpus-review report and both scripts are preserved in `INDEPENDENT_REVIEW_CONFIRMATION_ORIGINAL.md`, `review83.py`, and `trace83.py`. Their SHA-256 prefixes are respectively `d400ca4d`, `bb3675ab`, and `bfe52279`. The two scripts were replayed locally: 7,885 and 1,020 assertions passed. The independent host reported CLEAN_VERIFY exit 0 for both the original FullProject and the first CorpusReview. This was a structural validation, not a Lean kernel test of Phase 3.0083. The 26 candidates remain pending. No new phase is opened.

## 1. Finite Green correction and the energy bridge

For the full q-ary word chart through depth K-1 (K >= 1), let H be the grounded finite network operator from `LocalStars/Green/LocalStar/GreenCore.lean`. Its frontier shunt is q; it has no incoming root shunt. The normal Gram matrix is G = H + e_root e_root^T. With Hu=j and Hw=e_root, the formula a=u-u(root)/(1+w(root))*w solves Ga=j. The existing `gcol` construction gives w(root)=1/csing > 0 using `csing_pos`. The denominator is therefore nonzero. `solveK` alone is not the finite Gram inverse. For K=1 the root is itself the frontier, so both shunts contribute at the same vertex. This is a proposed cross-carrier bridge, not a new Green solver.

The first formal priority is the finite chart identity E(sum a_v N_v)=energy0(a)+a(root)^2. The coordinate comparison must include the incoming edge, the q outgoing frontier edges, and exterior zeros. With the convention parent minus child, the normal sum is the *negative* potential gradient of the zero-extended chart coefficients. Transport the existing FinCoercive and TreeSchur results only after proving the energy/operator identity. No claim that these are new results in the LocalStar corpus.

## 2. Root mode and the exact rebased R242 offset

Let B be the canonical selected sector of arity t>=2 and A a finite subset of its child labels. Set f(i)=1_A(i)-|A|/t. On a nonempty selected word of depth m with first chronological child i, the normal potential pinned at the incoming parent is 1-1_A(i). The root mode potential with amplitude -f(i) is -f(i)(1-t^(-m)), vanishing at the sector root. Their difference in that gauge is 1-|A|/t - f(i)t^(-m). The plus sign before the decaying term in the independent review is a transcription/algebra error; its absolute-error estimate is unchanged. The earlier amplitude +f was already corrected to -f.

`PHASE_II/RESEARCH_R241_Q_STAGE_BRIDGE/R241_StageBridge.lean`, `r241SectorInput`, rebases at the sector root, not its parent. `Interfaces/LocalGlobalBridge/Rootless_Global/G0j44GaugeTransport.lean`, `omegaPinnedRealRebase_potential`, supplies the subtraction of the root value. Hence in the actual R242 input convention the rational offset is c=-|A|/t and the deviation is -f(i)t^(-m). Its square is bounded by t^(-2m) <= 2^(-k) for m>=k. Use N=1 in `r242_reminimize_of_offset_eventual` to avoid a nonempty-word case split at the root; N=0 also works with a separate root/k=0 check. The relative word convention is newest child first in Lean, so the first chronological child must be extracted from the older end of the word.

Reuse G560 (`omegaHaarRootModePot`, `omegaHaarRootModeStage_potential`) and G552 (`omegaHaarCompletion_reminimize_fixesStage`) to build the actual represented mode. Then prove the rebased potential identity for the normal and apply R242, followed by G420/G450/G441 for energy/pairing. The formula is restricted to subsets of a common canonical selected sector unless the appropriate extension is independently established. No kernel proof of that identification is claimed here.

## 3. G435 means zero-mean details, not zero-mean boundary values

Actual source: `Interfaces/LocalGlobalBridge/Rootless_Global/G435BalancedHaarImage.lean`, `OmegaHaarFiniteBalanced`, requires for every n that the level mean of the restriction of the *FinPot coefficients* at level succ n is zero. It does not impose zero means on the original boundary data. G398 (`omegaCylinderLevelDetail`, `omegaLevelHaarAnalyze`, `omegaLevelHaarSynth_analyze`) already computes balanced details by subtracting the lifted parent mean. G425 (`omegaCylinderCodePot`) turns the finite leaf data into the FinPot of those details, and G435 (`omegaHaarWordPot_balanced`) establishes the required balance. G405 handles zero detail under refinement. Thus the raw trace h must not be used directly as the FinPot.fn table.

For a rational Kirchhoff flow w through depth N, include the incoming value w(root). Set U(child)=U(parent)-w(child) and h(v)=U(v)-w(v)/(q-1), q>=2. Then

    sum_child h(child)/q = U(v) - sum_child w(child)/(q-1) = h(v).
    d(child)=h(child)-h(parent)=(w(parent)-q*w(child))/(q-1).
    sum_child d(child)=0.

After removal of the radial component, w(root)=0 and h(root)=U(root). Choose the finite cylinder at level N with leaf table h. Repeated means recover h on every earlier level. Analysis therefore recovers the above details and the base h(root); it does not discard the base. This is the missing analysis map from front data to balanced Haar coefficients.

## 4. Explicit reconstruction check for the proposed finite Haar lift

Write r=1/q. For a path v_0=root,...,v_m, put d_i=h(v_i)-h(v_{i-1}) (extend h constantly below the frontier). The relation w(v_i)=U(v_{i-1})-U(v_i) implies

    U(v_i)=r U(v_{i-1})+(1-r)h(v_i).

Since w(root)=0, solving this recurrence gives

    U(v_m)=h(root)+sum_{i=1}^{min(m,N)} d_i(1-r^(m-i+1)).

Proof: substitute h(v_j)=h(root)+sum_{i<=j} d_i in the finite geometric convolution, or verify the recurrence by induction. This is precisely the sum of shifted Haar potential profiles on the path (G420, G441, G447). Off-path blocks must be proved to vanish on the selected word, using the existing suffix/cone lemmas, rather than assumed. Beyond the frontier, h is constant, w divides by q per step and tail energy per frontier node is w(v)^2/(q-1). The depth-zero case after balancing is the constant potential with zero sector energy. The q=1 case is not covered by this argument.

Use G447 `omegaHaarFiniteLift`, G543 `omegaHaarFiniteNamedStage`, and G477 for the represented Kirchhoff continuation. A formal proof must still match the exact chart orientation and ancestry, all outside-sector drops, the named inclusion, and the radial subtraction. The identities above are proved algebraically in the regular rational model; they are not Lean statements on the actual named carrier yet. Rational Galerkin witnesses and the full constructive orthogonal decomposition remain open. No Rev48 or T19 closure is inferred.

## 5. Next round and exact checks

First await the actual integration export of patched 3.0082 and isolated profiles for the 26 candidates of 3.0083. Preserve the existing source and graph hashes. Then prioritize the normal-energy bridge, finite Gram/Green transport, and the finite Haar front analysis. The root-mode identity can proceed independently. No refactor with reverse phase imports is authorized by this review.

`FRONTIER_HAAR_EXACT_CHECK.py` tests the corrected signed rebased offset (including the root), rational details, recovery of means from leaf data, equality of the path-profile lift with the independently integrated flows, and exact tail identities. All checks are rational finite model tests, including nonradial flows and depth zero, not a substitute for kernel or general representability proofs. See the accompanying replay log.
