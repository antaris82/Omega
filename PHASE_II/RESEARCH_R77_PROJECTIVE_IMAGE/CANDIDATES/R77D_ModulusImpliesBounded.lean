import ConsolidatedR76.ProjectiveImage

open CSR CRing TField TOField ListOps TreeR

namespace LocalStar
namespace Rootless

open Energy

-- R77 mathematical candidate 1: projection energy is monotone along the *actual* anchor order.
theorem r77_projection_energy_monotone (p : OmegaNode TreeN.zero)
    (x : R75ProjectionLimit p) (a d : OmegaHaarAnchorIndex)
    (h : OmegaHaarAnchorLE a d) :
    omegaHaarCompletion_energy p (x.components a).val ≤
      omegaHaarCompletion_energy p (x.components d).val := by
  have he := congrArg Subtype.val (x.compatible a d h)
  change omegaHaarCompletion_reminimize p a (x.components d).val =
    (x.components a).val at he
  rw [← he]
  exact omegaHaarCompletion_reminimize_energy_le p a (x.components d).val

-- R77 mathematical candidate 2: the directed Cauchy modulus ALONE implies a global bound.
-- Uses G555 Pythagoras and G537 common upper anchors, no division, square root or choice.
theorem r77_modulated_implies_bounded (p : OmegaNode TreeN.zero)
    (x : R75ProjectionLimit p) (h : R76EnergyModulated p x) :
    ∃ M : TreeR QStar, R76EnergyBounded p x M := by
  obtain ⟨a, ha⟩ := h TreeN.zero
  let M := omegaHaarCompletion_energy p (x.components a).val +
    TreeR.ofQ (eps (K := QStar) TreeN.zero)
  refine ⟨M, ?_⟩
  intro d
  obtain ⟨s, hds, has⟩ := omegaHaarAnchorLE_common d a
  have hp : omegaHaarCompletion_reminimize p a (x.components s).val =
      (x.components a).val := by
    have hc := congrArg Subtype.val (x.compatible a s has)
    exact hc
  have hg : omegaHaarCompletion_energy p
      (omegaHaarCompletion_residual p a (x.components s).val) ≤
        TreeR.ofQ (eps (K := QStar) TreeN.zero) := by
    change omegaHaarCompletion_energy p
      (omegaHaarCompletion_difference p (x.components s).val
        (omegaHaarCompletion_reminimize p a (x.components s).val)) ≤ _
    rw [hp]
    exact ha a s (omegaHaarAnchorLE_refl a) has
  have hs : omegaHaarCompletion_energy p (x.components s).val ≤ M := by
    rw [omegaHaarCompletion_reminimize_pythagoras p a (x.components s).val, hp]
    exact TreeR.add_le_add_left
      (omegaHaarCompletion_energy p (x.components a).val) hg
  exact TreeR.le_trans (r77_projection_energy_monotone p x d s hds) hs

#print axioms LocalStar.Rootless.r76C_projection_gap_le_residual
#print axioms LocalStar.Rootless.r76C_image_energyModulated
#print axioms LocalStar.Rootless.r76C_image_energyBounded
#print axioms LocalStar.Rootless.r76C_projectionLimit_ext
#print axioms LocalStar.Rootless.r76C_stationary_in_image
#print axioms LocalStar.Rootless.r76C_stationary_iff_fixed
#print axioms LocalStar.Rootless.r77_projection_energy_monotone
#print axioms LocalStar.Rootless.r77_modulated_implies_bounded

end Rootless
end LocalStar
