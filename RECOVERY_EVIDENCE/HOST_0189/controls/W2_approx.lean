import Phase3_0189.GenesisFoilSelection
import Phase3_0189.GenesisDRPRateIdentifiability
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
open LocalStar.SComplex
local notation "F" => TreeR QStar

theorem w2_approx (e a b η : F) (hu : a*a+b*b = 𝟙)
    (h : ffFoilTilt e a b ≤ (𝟙 + -e)+η) : (e+e)*(b*b) ≤ η + -η :=
    ff_foil_tilt_approx_bound e a b η hu h
#print axioms LocalStar.Rootless.w2_approx
