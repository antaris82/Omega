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

theorem p1 (p : N) (l r : H p) (ho : B p l r = 𝟘) :
    B p l (ffFoilAxisTurn p l r (A p l r)) = B p l l * B p r r := ff_foil_axis_turn_left_pair p l r ho
theorem p2 (p : N) (l r y : H p) : B p y (ffFoilAxisTurn p l r y) = 𝟘 := ff_foil_axis_turn_tangent p l r y
theorem p3 (k z : F) (hz : z*(𝟙+k*k) = 𝟙) :
    ((𝟙 + -(k*k))*z)*((𝟙 + -(k*k))*z)+((k+k)*z)*((k+k)*z) = 𝟙 := ff_foil_pulled_cayley_unit k z hz
#print axioms LocalStar.Rootless.p1
#print axioms LocalStar.Rootless.p2
#print axioms LocalStar.Rootless.p3
