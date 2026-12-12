import GenesisDRPPhaseReadBoundary
import GenesisDRPXorBoundary
open CSR CRing TreeR
namespace LocalStar.Rootless
local notation "N" => OmegaNode TreeN.zero
local notation "H" => OmegaHaarNamedEnergyCompletion
theorem c1 (P : Prop) : P ∨ ¬P := Classical.em P
end LocalStar.Rootless
#print axioms LocalStar.Rootless.c1
