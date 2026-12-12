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

theorem w2 (p : N) (l r : H p) (ho : B p l r = 𝟘) :
    B p r (ffFoilAxisTurn p l r (A p l r)) = B p l l * B p r r := by
  rw [ff_foil_axis_turn_right_pair p l r ho]
#print axioms LocalStar.Rootless.w2
