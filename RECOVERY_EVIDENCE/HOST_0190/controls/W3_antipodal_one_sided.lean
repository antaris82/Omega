import Phase3_0190.GenesisFoilResidualRace
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless

local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
local notation "A" => omegaHaarCompletion_add
local notation "S" => omegaHaarCompletion_scale
local notation "B" => omegaHaarCompletion_pair
local notation "P" => omegaHaarCompletion_reminimize
local notation "E" => omegaHaarCompletion_energy
local notation "Z" => omegaHaarCompletion_zero

theorem w3_one_sided (r v : F) (hp : r+v = 𝟘) : r = 𝟘 ∧ v = 𝟘 :=
    ff_foil_affine_antipodal_dark r v hp hp
#print axioms LocalStar.Rootless.w3_one_sided
