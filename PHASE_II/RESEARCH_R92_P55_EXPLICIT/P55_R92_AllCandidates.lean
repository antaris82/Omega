import Rootless_Global.G575HaarBinarySpectralTarget
import Rootless_Global.G534HaarConeEnergyApproximation
import Rootless_Global.G560HaarRootModeStage
import Rootless_Global.G561HaarBinaryTernaryWitness
import Rootless_Global.G562HaarConcreteNoncommutativity

open CSR CRing TField TOField ListOps TreeR

namespace LocalStar
namespace Rootless

open Energy FTree Ground

theorem p55C_stageTrace_of_geometricSquareBound
    (root : OmegaNode TreeN.zero) (b : TreeN)
    (U : OmegaNode TreeN.zero → TreeR QStar)
    (x : OmegaHaarBalancedStage b)
    (hbound : ∀ w : Word (Child (TreeN.succ (TreeN.succ b))),
      (U (omegaSelectedWordNode TreeN.zero root w) +
        -omegaHaarStagePotential root b x (omegaSelectedWordNode TreeN.zero root w)) *
      (U (omegaSelectedWordNode TreeN.zero root w) +
        -omegaHaarStagePotential root b x (omegaSelectedWordNode TreeN.zero root w)) ≤
      TreeR.ofQ (omegaNoteDecay (TreeN.succ b) (Word.depth w)) *
        TreeR.ofQ (omegaNoteDecay (TreeN.succ b) (Word.depth w))) :
    OmegaHaarStageTrace root b U x := by
  let q := TreeN.succ (TreeN.succ b)
  have hn : OmegaSelectedRealMeanSquareNull root q
      (fun v => U v + -omegaHaarStagePotential root b x v) := by
    intro k
    refine ⟨k, ?_⟩
    intro n hkn
    apply omegaRealCylinderPair_square_bound q n (natCast_pos (TreeN.zero_lt_succ _))
    intro w hw
    have he := hbound w
    rw [omegaSectorWords_depth q n w hw] at he
    exact TreeR.le_trans he (omegaHaarWitnessDecay_square b n k hkn)
  have hself := omegaHaarStageTrace_self root b x
  unfold OmegaHaarStageTrace at hself ⊢
  exact omegaRealCylinderTrace_of_nullDifference _ root
    (omegaHaarStagePotential root b x) U _ hself hn

def p55C_ternaryInput (o : OmegaNode TreeN.zero) :
    OmegaNode TreeN.zero → TreeR QStar :=
  (omegaPinnedRealRebase
    (omegaHaarNamedEnergyCompletion_pinned o (omegaHaarBinarySpectralVector o))
    (omegaHaarWitnessTernaryIndex o).root).potential

theorem p55C_ternarySectorStage_eq_of_geometricSquareBound
    (o : OmegaNode TreeN.zero)
    (x : OmegaHaarBalancedStage TreeN.one)
    (hbound : ∀ w : Word (Child (TreeN.succ (TreeN.succ TreeN.one))),
      (p55C_ternaryInput o
        (omegaSelectedWordNode TreeN.zero (omegaHaarWitnessTernaryIndex o).root w) +
        -omegaHaarStagePotential (omegaHaarWitnessTernaryIndex o).root TreeN.one x
          (omegaSelectedWordNode TreeN.zero (omegaHaarWitnessTernaryIndex o).root w)) *
      (p55C_ternaryInput o
        (omegaSelectedWordNode TreeN.zero (omegaHaarWitnessTernaryIndex o).root w) +
        -omegaHaarStagePotential (omegaHaarWitnessTernaryIndex o).root TreeN.one x
          (omegaSelectedWordNode TreeN.zero (omegaHaarWitnessTernaryIndex o).root w)) ≤
      TreeR.ofQ (omegaNoteDecay (TreeN.succ TreeN.one) (Word.depth w)) *
        TreeR.ofQ (omegaNoteDecay (TreeN.succ TreeN.one) (Word.depth w))) :
    omegaHaarCompletion_sectorStage o (omegaHaarWitnessTernaryIndex o)
        (omegaHaarBinarySpectralVector o) = x := by
  let d := omegaHaarWitnessTernaryIndex o
  have ht : OmegaHaarStageTrace d.root d.b (p55C_ternaryInput o) x :=
    p55C_stageTrace_of_geometricSquareBound d.root d.b
      (p55C_ternaryInput o) x hbound
  exact omegaHaarStageTrace_unique d (p55C_ternaryInput o)
    (omegaHaarCompletion_sectorStage o d (omegaHaarBinarySpectralVector o)) x
    (omegaHaarCompletion_sectorStage_trace o d (omegaHaarBinarySpectralVector o)) ht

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

#print axioms LocalStar.Rootless.p55C_stageTrace_of_geometricSquareBound
#print axioms LocalStar.Rootless.p55C_ternarySectorStage_eq_of_geometricSquareBound
#print axioms LocalStar.Rootless.p55E_binaryAmplitude_balanced
#print axioms LocalStar.Rootless.p55E_binaryTarget_potential
#print axioms LocalStar.Rootless.p55F_mode_of_explicitBinaryEstimates
#print axioms LocalStar.Rootless.p55G_binaryVector_pinned
