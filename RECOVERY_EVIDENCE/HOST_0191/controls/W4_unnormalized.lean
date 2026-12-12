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

theorem w4_pair (p v : N) (k : TreeN) (c d : Child (r248Arity k))
    (h : c ≠ d) (i j : TreeN) (a b : F) (x y : H p) :
    B p (ffFoilCellReflect p v k c d i j a b x) (ffFoilCellReflect p v k c d i j a b y) = B p x y :=
    ff_foil_cell_reflect_pair p v k c d h i j a b rfl x y
#print axioms LocalStar.Rootless.w4_pair
