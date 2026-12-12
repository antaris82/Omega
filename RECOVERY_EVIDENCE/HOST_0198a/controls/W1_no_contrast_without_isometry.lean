import GenesisDRPPhaseReadBoundary
import GenesisDRPXorBoundary
open CSR CRing TreeR
namespace LocalStar.Rootless
local notation "N" => OmegaNode TreeN.zero
local notation "H" => OmegaHaarNamedEnergyCompletion
-- mutant: residual equality without the isometry hypothesis
theorem w1 (p : N) (a : OmegaHaarAnchorIndex) (T : H p → H p) (x y : H p)
    (hp : omegaHaarCompletion_energy p (omegaHaarCompletion_reminimize p a (omegaHaarCompletion_difference p (T x) (T y))) =
      omegaHaarCompletion_energy p (omegaHaarCompletion_difference p x y)) :
    omegaHaarCompletion_residual p a (T x) = omegaHaarCompletion_residual p a (T y) :=
  ff_phase_cut_preservation_no_residual_contrast p a T x y (by assumption) hp
end LocalStar.Rootless
