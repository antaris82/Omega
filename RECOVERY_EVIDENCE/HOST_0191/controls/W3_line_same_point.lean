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

theorem w3_line (p : N) (r vv : H p) (a : F) (ha : A p r (S p a vv) = Z p) :
    r = Z p ∧ vv = Z p :=
    ff_foil_affine_line_two_zeros p r vv a a rfl ha ha
#print axioms LocalStar.Rootless.w3_line
