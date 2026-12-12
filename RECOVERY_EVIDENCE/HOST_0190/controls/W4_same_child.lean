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

theorem w4_same_child (p v : N) (b : TreeN) (c : Child (r248Arity b)) (a e f k : F) :
    B p (ffFoilRaceCell p v b c a e) (ffFoilRaceCell p v b c f k) = 𝟘 :=
    ff_foil_race_cells_orthogonal p v b c c rfl a e f k
#print axioms LocalStar.Rootless.w4_same_child
