import ConsolidatedR85.HaarEnergyNorm
import ConsolidatedR73.HilbertBridges
import Rootless_Global.G558HaarCompletionCommutator

open CSR CRing TField TOField ListOps TreeR
namespace LocalStar
namespace Rootless

/-- Abstand auf dem global benannten Haar-Träger, keine zusätzliche Vollständigkeit. -/
def r86C_haarDist (p : OmegaNode TreeN.zero)
    (A B : OmegaHaarNamedEnergyCompletion p) : TreeR QStar :=
  r85D_energyNorm p (omegaHaarCompletion_difference p A B)

theorem r86C_haarDist_nonneg (p : OmegaNode TreeN.zero)
    (A B : OmegaHaarNamedEnergyCompletion p) :
    (𝟘 : TreeR QStar) ≤ r86C_haarDist p A B :=
  r85D_energyNorm_nonneg p _

theorem r86C_haarDist_square (p : OmegaNode TreeN.zero)
    (A B : OmegaHaarNamedEnergyCompletion p) :
    r86C_haarDist p A B * r86C_haarDist p A B = r73HaarSqDist p A B := by
  exact r85D_energyNorm_square p (omegaHaarCompletion_difference p A B)

theorem r86C_haarDist_zero_iff (p : OmegaNode TreeN.zero)
    (A B : OmegaHaarNamedEnergyCompletion p) :
    r86C_haarDist p A B = 𝟘 ↔ A = B := by
  exact (r85D_energyNorm_zero_iff p (omegaHaarCompletion_difference p A B)).trans
    (omegaHaarCompletion_difference_zero_iff p A B)

end Rootless
end LocalStar
