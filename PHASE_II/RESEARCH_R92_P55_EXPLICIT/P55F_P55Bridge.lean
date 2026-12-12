import Rootless_Global.G575HaarBinarySpectralTarget
import Rootless_Global.G560HaarRootModeStage


open CSR CRing TField TOField ListOps TreeR

namespace LocalStar
namespace Rootless

open Energy

def p55F_binaryInput (o : OmegaNode TreeN.zero) :
    OmegaNode TreeN.zero → TreeR QStar :=
  (omegaPinnedRealRebase
    (omegaHaarNamedEnergyCompletion_pinned o
      (omegaHaarCompletion_reminimize o (omegaHaarWitnessTernaryIndex o)
        (omegaHaarBinarySpectralVector o)))
    (omegaHaarWitnessBinaryIndex o).root).potential

def P55BinaryGeometricEstimate (o : OmegaNode TreeN.zero) : Prop :=
  ∀ w : Word (Child (TreeN.succ (TreeN.succ TreeN.zero))),
    (p55F_binaryInput o (omegaSelectedWordNode TreeN.zero o w) +
      -omegaHaarStagePotential o TreeN.zero (p55E_binaryTarget o)
        (omegaSelectedWordNode TreeN.zero o w)) *
    (p55F_binaryInput o (omegaSelectedWordNode TreeN.zero o w) +
      -omegaHaarStagePotential o TreeN.zero (p55E_binaryTarget o)
        (omegaSelectedWordNode TreeN.zero o w)) ≤
    TreeR.ofQ (omegaNoteDecay TreeN.one (Word.depth w)) *
      TreeR.ofQ (omegaNoteDecay TreeN.one (Word.depth w))

def P55BinaryStageScale (o : OmegaNode TreeN.zero) : Prop :=
  omegaHaarCompletion_includeUnion o
    (omegaHaarGlobalUnion_include (omegaHaarWitnessBinaryIndex o)
      (p55E_binaryTarget o)) =
    omegaHaarCompletion_scale o omegaHaarBinarySpectralLambda
      (omegaHaarBinarySpectralVector o)

theorem p55F_mode_of_explicitBinaryEstimates (o : OmegaNode TreeN.zero)
    (hdec : P55BinaryGeometricEstimate o)
    (hscale : P55BinaryStageScale o) :
    OmegaHaarAngleMode o (omegaHaarWitnessBinaryIndex o)
      (omegaHaarWitnessTernaryIndex o) omegaHaarBinarySpectralLambda
      (omegaHaarBinarySpectralVector o) := by
  apply omegaHaarAngleMode_of_selectedTrace o
    (omegaHaarWitnessBinaryIndex o) (omegaHaarWitnessTernaryIndex o)
    omegaHaarBinarySpectralLambda (omegaHaarBinarySpectralVector o)
    (omegaHaarBinarySpectralVector_fixed o) (p55E_binaryTarget o)
  · exact p55C_stageTrace_of_geometricSquareBound
      (omegaHaarWitnessBinaryIndex o).root
      (omegaHaarWitnessBinaryIndex o).b
      (p55F_binaryInput o) (p55E_binaryTarget o) hdec
  · exact hscale

end Rootless
end LocalStar
