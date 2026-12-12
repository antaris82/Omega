import Phase3_0189.GenesisFoilSelection
import Phase3_0189.GenesisDRPRateIdentifiability
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
open LocalStar.SComplex
local notation "F" => TreeR QStar

theorem w3_quad (k l m a b : F) (hu : a*a+b*b = 𝟙) :
    ffDRPEnsembleSum (ffDRPQuad k l m) ffDRPAxisEnsemble =
      ffDRPEnsembleSum (ffDRPQuad k l m) (ffDRPCoherentEnsemble a b) + 𝟙 := by
    rw [ff_drp_ensemble_same_quadratics k l m a b hu]
#print axioms LocalStar.Rootless.w3_quad
