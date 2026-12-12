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

theorem p1_budget (w v l r s : F) (hw : w+v = 𝟙)
    (hb : s < l+r) (hl : l ≤ w*s) (hr : r ≤ v*s) : False :=
    ff_foil_race_no_double_before_total w v l r s hw hb hl hr
theorem p2_cross (p v : N) (k : TreeN) (c d : Child (r248Arity k))
    (h : c ≠ d) (i j : TreeN) (a b : F) :
    B p (M p v k (ffBufferWord k d j))
      (ffFoilCellReflect p v k c d i j a b (M p v k (ffBufferWord k c i))) = -(two*a*b) :=
    ff_foil_cell_reflect_cross p v k c d h i j a b
theorem p3_pair (p v : N) (k : TreeN) (c d : Child (r248Arity k))
    (h : c ≠ d) (i j : TreeN) (a b : F) (hn : a*a+b*b = 𝟙) (x y : H p) :
    B p (ffFoilCellReflect p v k c d i j a b x) (ffFoilCellReflect p v k c d i j a b y) = B p x y :=
    ff_foil_cell_reflect_pair p v k c d h i j a b hn x y
#print axioms LocalStar.Rootless.p1_budget
#print axioms LocalStar.Rootless.p2_cross
#print axioms LocalStar.Rootless.p3_pair
