import Phase3_0189.GenesisFoilSelection
import Phase3_0189.GenesisDRPRateIdentifiability
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
open LocalStar.SComplex
local notation "F" => TreeR QStar

theorem w4_interval (x y b t e d : F)
    (hx : absR (x + -b) ≤ e) (hy : absR (y + -t) ≤ d)
    (hgap : e+b < t) : x < y :=
    ff_foil_separated_interval x y b t e d hx hy hgap
#print axioms LocalStar.Rootless.w4_interval
