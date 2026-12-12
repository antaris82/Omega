import Phase3_0196.GenesisDRPFourSourceSharp
import Phase3_0196.GenesisDRPWordBank
import Phase3_0196.GenesisDRPWordDistance
import Phase3_0196.GenesisDRPProductVisible
import Phase3_0196.GenesisDRPExclusiveDistance
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
local notation "E" => omegaHaarCompletion_energy
theorem c1 (P : Prop) : P ∨ ¬P := Classical.em P
end LocalStar.Rootless
#print axioms LocalStar.Rootless.c1
