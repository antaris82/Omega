import Phase3_0192.GenesisFoilExteriorBudget
import Phase3_0158.SharedRecordBankShadow
open CSR CRing TField TOField TreeR ListOps
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
local notation "B" => omegaHaarCompletion_pair
local notation "E" => omegaHaarCompletion_energy
local notation "A" => omegaHaarCompletion_add
local notation "S" => omegaHaarCompletion_scale
local notation "P" => omegaHaarCompletion_reminimize
local notation "L" => ffLateralLimit
local notation "I" => cnnaMemory_iter
local notation "Y" => ffLateralIn
local notation "X" => ffLateralOut

theorem c1_em (Q : Prop) : Q ∨ ¬Q := Classical.em Q
#print axioms LocalStar.Rootless.c1_em
