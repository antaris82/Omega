import Phase3_0195.GenesisFoilProjectiveBoundary
import Phase3_0195.GenesisFoilProductBoundary
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "F" => TreeR QStar
-- mutant: cross-product contrast without distinct cells
theorem w3 (p v : N) (n : TreeN) (c d : Child (r248Arity n)) (a b e f g h : F) :
    omegaHaarCompletion_energy p (omegaHaarCompletion_reminimize p (ffBufferRead v n c) (ffFoilCrossProduct p v n c d a b e f g h)) +
      -omegaHaarCompletion_energy p (omegaHaarCompletion_reminimize p (ffBufferRead v n d) (ffFoilCrossProduct p v n c d a b e f g h)) =
        (a*a)*(g*g+h*h)+ -((b*b)*(e*e+f*f)) :=
  ff_foil_cross_product_read_contrast p v n c d (by assumption) a b e f g h
end LocalStar.Rootless
