import Phase3_0194.GenesisFoilOutgoingOrientation
open CSR CRing TField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
theorem c1 (P : Prop) : P ∨ ¬P := Classical.em P
end LocalStar.Rootless
#print axioms LocalStar.Rootless.c1
