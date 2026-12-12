import Phase3_0195.GenesisFoilProjectiveBoundary
import Phase3_0195.GenesisFoilProductBoundary
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "F" => TreeR QStar
theorem c1 (P : Prop) : P ∨ ¬P := Classical.em P
end LocalStar.Rootless
#print axioms LocalStar.Rootless.c1
