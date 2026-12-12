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
-- mutant: impossibility claimed for the larger threshold a*a (false: beta < alpha is attainable)
theorem w3 (p : N) (lu lv ru rv : H p) (a b : F)
    (hn : a*a+b*b = 𝟙) (hab : b*b ≤ a*a)
    (hx : ∀ t : F, t = b ∨ t = -b →
        ffDRPFourRead p ru rv a t < (a*a)*(ffDRPFourRead p lu lv a t+ffDRPFourRead p ru rv a t))
    (hy : ∀ t : F, t = a ∨ t = -a →
        ffDRPFourRead p lu lv b t < (a*a)*(ffDRPFourRead p lu lv b t+ffDRPFourRead p ru rv b t)) : False :=
  ff_drp_four_source_not_all_strict p lu lv ru rv a b hn hab hx hy
end LocalStar.Rootless
