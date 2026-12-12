import Phase3_0191.GenesisFoilCellMixing
import Phase3_0191.GenesisFoilRaceBudget
import Phase3_0191.GenesisFoilAffineSegment
open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless

local notation "N" => OmegaNode TreeN.zero
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
local notation "A" => omegaHaarCompletion_add
local notation "S" => omegaHaarCompletion_scale
local notation "B" => omegaHaarCompletion_pair
local notation "M" => ffBufferMode
local notation "two" => omegaRealTwo
local notation "Z" => omegaHaarCompletion_zero

theorem w1_budget (w v l r s : F) (hw : w+v = 𝟙)
    (hb : s ≤ l+r) (hl : l ≤ w*s) (hr : r ≤ v*s) : False :=
    ff_foil_race_no_double_before_total w v l r s hw hb hl hr
#print axioms LocalStar.Rootless.w1_budget
