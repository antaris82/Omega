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

theorem w4 (k z : F) (hz : z*(𝟙+k*k) = 𝟙) :
    ((𝟙 + -(k*k))*z)*((𝟙 + -(k*k))*z)+(k*z)*(k*z) = 𝟙 := by
  have h := ff_foil_pulled_cayley_unit k z hz
  rw [← h]
#print axioms LocalStar.Rootless.w4
