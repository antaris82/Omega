import Rootless_Global.G550HaarCompletionBilinearEnergy
import Rootless_Global.G0j33LimitGradientEnergyBound

open CSR CRing TField TOField ListOps TreeR

namespace LocalStar.Rootless

/-- R60 candidate: only the passage to the limit. The explicitly named finite
Cauchy-Schwarz assumption is not discharged by this lemma; finite Lagrange
algebra is a separate obligation. This is not a new kernel-checked result. -/
theorem r60_haarPair_square_le_energyProduct_of_finite
    (p : OmegaNode TreeN.zero)
    (A B : OmegaHaarNamedEnergyCompletion p)
    (hF : ∀ F : List (OmegaOrientedEdge TreeN.zero),
      omegaRealPrimitiveCross F
        (omegaHaarNamedEnergyCompletion_pinned p A).potential
        (omegaHaarNamedEnergyCompletion_pinned p B).potential *
      omegaRealPrimitiveCross F
        (omegaHaarNamedEnergyCompletion_pinned p A).potential
        (omegaHaarNamedEnergyCompletion_pinned p B).potential ≤
      omegaRealEnergyOn (omegaHaarNamedEnergyCompletion_pinned p A).potential F *
      omegaRealEnergyOn (omegaHaarNamedEnergyCompletion_pinned p B).potential F) :
    omegaHaarCompletion_pair p A B * omegaHaarCompletion_pair p A B ≤
      omegaHaarCompletion_energy p A * omegaHaarCompletion_energy p B := by
  apply omegaConverges_le_of_pointwise
    (fun n =>
      omegaRealPrimitiveCross (omegaEdgeExhaustion n)
        (omegaHaarNamedEnergyCompletion_pinned p A).potential
        (omegaHaarNamedEnergyCompletion_pinned p B).potential *
      omegaRealPrimitiveCross (omegaEdgeExhaustion n)
        (omegaHaarNamedEnergyCompletion_pinned p A).potential
        (omegaHaarNamedEnergyCompletion_pinned p B).potential)
    (fun n =>
      omegaRealEnergyOn (omegaHaarNamedEnergyCompletion_pinned p A).potential
        (omegaEdgeExhaustion n) *
      omegaRealEnergyOn (omegaHaarNamedEnergyCompletion_pinned p B).potential
        (omegaEdgeExhaustion n))
  · exact TreeR.converges_mul
      (omegaHaarCompletion_pair_converges p A B)
      (omegaHaarCompletion_pair_converges p A B)
  · exact TreeR.converges_mul
      (omegaHaarCompletion_exhaustion_converges p A)
      (omegaHaarCompletion_exhaustion_converges p B)
  · intro n
    exact hF (omegaEdgeExhaustion n)

end LocalStar.Rootless

#print axioms LocalStar.Rootless.r60_haarPair_square_le_energyProduct_of_finite
