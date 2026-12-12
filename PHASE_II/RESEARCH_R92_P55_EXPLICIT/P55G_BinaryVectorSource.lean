import Rootless_Global.G562HaarConcreteNoncommutativity
import Rootless_Global.G575HaarBinarySpectralTarget

open CSR CRing TField TOField ListOps TreeR

namespace LocalStar
namespace Rootless

open Energy

theorem p55G_binaryVector_pinned (o : OmegaNode TreeN.zero) :
    (omegaHaarNamedEnergyCompletion_pinned o (omegaHaarBinarySpectralVector o)).potential =
      fun v => omegaHaarWitnessBinaryPotential o v +
        -omegaHaarWitnessBinaryPotential o o := by
  unfold omegaHaarBinarySpectralVector
  rw [omegaHaarCompletion_reminimize_pinned,
      omegaHaarTernaryCommutatorWitness_binaryStage]
  funext v
  change omegaHaarStagePotential o TreeN.zero (omegaHaarWitnessBinaryStage o) v +
    -omegaHaarStagePotential o TreeN.zero (omegaHaarWitnessBinaryStage o) o = _
  rfl

end Rootless
end LocalStar
