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

theorem w2_cross (p v : N) (k : TreeN) (c d : Child (r248Arity k))
    (h : c ≠ d) (i j : TreeN) (a b : F) :
    B p (M p v k (ffBufferWord k d j))
      (ffFoilCellReflect p v k c d i j a b (M p v k (ffBufferWord k c i))) = two*a*b := by
  rw [ff_foil_cell_reflect_cross p v k c d h i j a b]
#print axioms LocalStar.Rootless.w2_cross
