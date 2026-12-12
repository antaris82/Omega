import Phase3_0189.GenesisFoilSelection
import Phase3_0189.GenesisDRPRateIdentifiability
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
open LocalStar.SComplex
local notation "F" => TreeR QStar

theorem w1_tilt (e a b : F) (hu : a*a+b*b = 𝟙) :
    ffFoilTilt e a b = (𝟙 + -e)+e*(b*b) := by
    rw [ff_foil_tilt_identity e a b hu]
#print axioms LocalStar.Rootless.w1_tilt
