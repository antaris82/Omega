import Phase3_0197.GenesisFoilLogicalBoundary
import Phase3_0197.GenesisDRPAffineResponse
open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless
-- mutant: certified first-hit cut for every sequence (this is LPO)
theorem w2 (p : TreeN → Bool) : Nonempty (OmegaCertifiedCut (omegaFirstHitData p)) :=
  ff_foil_logical_first_hit_dense p
end LocalStar.Rootless
