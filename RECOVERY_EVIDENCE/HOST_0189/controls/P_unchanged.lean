import Phase3_0189.GenesisFoilSelection
import Phase3_0189.GenesisDRPRateIdentifiability
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
open LocalStar.SComplex
local notation "F" => TreeR QStar

theorem p1_tilt (e a b : F) (hu : a*a+b*b = 𝟙) :
    ffFoilTilt e a b = (𝟙 + -e)+(e+e)*(b*b) := ff_foil_tilt_identity e a b hu
theorem p2_quad (k l m a b : F) (hu : a*a+b*b = 𝟙) :
    ffDRPEnsembleSum (ffDRPQuad k l m) ffDRPAxisEnsemble =
      ffDRPEnsembleSum (ffDRPQuad k l m) (ffDRPCoherentEnsemble a b) :=
    ff_drp_ensemble_same_quadratics k l m a b hu
theorem p3_interval (x y b t e d : F)
    (hx : absR (x + -b) ≤ e) (hy : absR (y + -t) ≤ d) (hgap : e+b+d < t) : x < y :=
    ff_foil_separated_interval x y b t e d hx hy hgap
#print axioms LocalStar.Rootless.p1_tilt
#print axioms LocalStar.Rootless.p2_quad
#print axioms LocalStar.Rootless.p3_interval
