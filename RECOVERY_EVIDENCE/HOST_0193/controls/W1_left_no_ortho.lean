import Phase3_0193.GenesisFoilPulledFeedback
open CSR CRing TField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "N" => OmegaNode TreeN.zero
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
local notation "B" => omegaHaarCompletion_pair
local notation "A" => omegaHaarCompletion_add
local notation "S" => omegaHaarCompletion_scale
local notation "E" => omegaHaarCompletion_energy
local notation "P" => omegaHaarCompletion_reminimize
local notation "W" => ffDRPProtectedRounds
local notation "X" => ffDRPSourceOnly
local notation "ord" => (TreeN.succ (TreeN.succ TreeN.two))

theorem w1 (p : N) (l r : H p) :
    B p l (ffFoilAxisTurn p l r (A p l r)) = B p l l * B p r r :=
    ff_foil_axis_turn_left_pair p l r rfl
#print axioms LocalStar.Rootless.w1
