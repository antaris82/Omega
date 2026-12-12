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
-- mutant: excess identity with (a*a + b*b) in place of (a*a - b*b)
theorem w1 (p : N) (lu lv ru rv : H p) (a b : F) (hn : a*a+b*b = 𝟙) :
    let total := (ffDRPFourPair p lu lv a b+ffDRPFourPair p ru rv a b)+(ffDRPFourPair p lu lv b a+ffDRPFourPair p ru rv b a)
    ffDRPFourPair p ru rv a b+ffDRPFourPair p lu lv b a =
      (b*b)*total+(𝟙+𝟙)*(a*a + b*b)*(E p ru+E p lv) :=
  ff_drp_four_source_excess_identity p lu lv ru rv a b hn
end LocalStar.Rootless
