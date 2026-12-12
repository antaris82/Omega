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

theorem w1_cell_energy (p v : N) (b : TreeN) (c : Child (r248Arity b)) (a d : F) :
    E p (ffFoilRaceCell p v b c a d) = a*a+d*d+a*d := by
    rw [ff_foil_race_cell_energy]
#print axioms LocalStar.Rootless.w1_cell_energy
