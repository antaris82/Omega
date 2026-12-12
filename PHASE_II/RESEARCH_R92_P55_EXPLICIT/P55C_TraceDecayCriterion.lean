import Rootless_Global.G575HaarBinarySpectralTarget
import Rootless_Global.G534HaarConeEnergyApproximation

open CSR CRing TField TOField ListOps TreeR

namespace LocalStar
namespace Rootless

open Energy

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
  unfold OmegaHaarStageTrace
  exact omegaRealCylinderTrace_of_nullDifference
    (natCast_pos (TreeN.zero_lt_succ q)) root
    (omegaHaarStagePotential root b x) U
    (omegaHaarFormEmbed (natCast_pos (TreeN.zero_lt_succ q))
      (le_of_lt (omegaHaarBranching_sub_one_pos b)) x.val)
    (omegaHaarStageTrace_self root b x) hn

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

end Rootless
end LocalStar
