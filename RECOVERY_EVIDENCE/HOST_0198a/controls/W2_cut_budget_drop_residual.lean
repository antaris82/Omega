import GenesisDRPPhaseReadBoundary
import GenesisDRPXorBoundary
open CSR CRing TreeR
namespace LocalStar.Rootless
local notation "N" => OmegaNode TreeN.zero
local notation "H" => OmegaHaarNamedEnergyCompletion
-- mutant: distance budget without the residual term
theorem w2 (p : N) (a : OmegaHaarAnchorIndex) (T : H p → H p) (x y : H p)
    (hi : omegaHaarCompletion_energy p (omegaHaarCompletion_difference p (T x) (T y)) =
      omegaHaarCompletion_energy p (omegaHaarCompletion_difference p x y)) :
    omegaHaarCompletion_energy p (omegaHaarCompletion_difference p x y) =
      omegaHaarCompletion_energy p (omegaHaarCompletion_reminimize p a (omegaHaarCompletion_difference p (T x) (T y))) :=
  ff_phase_cut_distance_budget p a T x y hi
end LocalStar.Rootless
