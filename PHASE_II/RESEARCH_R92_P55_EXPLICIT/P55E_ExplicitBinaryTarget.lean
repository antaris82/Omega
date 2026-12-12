import Rootless_Global.G560HaarRootModeStage
import Rootless_Global.G561HaarBinaryTernaryWitness

open CSR CRing TField TOField ListOps TreeR

namespace LocalStar
namespace Rootless

open Energy FTree Ground

def p55E_lambdaQ : QStar :=
  eps (K := QStar) (TreeN.succ (TreeN.succ TreeN.one))

def p55E_binaryAmplitude : OmegaFiniteSectorAmplitude TreeN.zero :=
  fun c => if c.idx = TreeN.zero then p55E_lambdaQ else -p55E_lambdaQ

theorem p55E_binaryAmplitude_balanced :
    FinSum.sumC (TreeN.succ TreeN.one) p55E_binaryAmplitude = 𝟘 := by
  change (𝟘 : QStar) + p55E_lambdaQ + -p55E_lambdaQ = 𝟘
  rw [zero_add, add_neg_cancel]

def p55E_binaryTarget (o : OmegaNode TreeN.zero) :
    OmegaHaarBalancedStage TreeN.zero :=
  omegaHaarRootModeStage (omegaHaarWitnessBinaryIndex o)
    p55E_binaryAmplitude p55E_lambdaQ

theorem p55E_binaryTarget_potential (o : OmegaNode TreeN.zero) :
    omegaHaarStagePotential o TreeN.zero (p55E_binaryTarget o) =
      fun v => TreeR.ofQ
        (omegaShiftedHaarMode TreeN.one o
          (omegaFiniteSectorAmplitudeExtend TreeN.zero p55E_binaryAmplitude) v +
          p55E_lambdaQ) := by
  exact omegaHaarRootModeStage_potential (omegaHaarWitnessBinaryIndex o)
    p55E_binaryAmplitude p55E_lambdaQ p55E_binaryAmplitude_balanced

end Rootless
end LocalStar
