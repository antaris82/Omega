import Rootless_Global.G586TernaryCorrectionLayers
import Rootless_Global.G446FiniteHaarBlockDecomposition
import Rootless_Global.G470HaarProjectionFormCompatibility
import Rootless_Global.G526HaarDirectedStages
import ConsolidatedR93.P55StageScale

open CSR CRing TField TOField ListOps TreeR

namespace LocalStar
namespace Rootless

open Energy FTree Ground


abbrev p55H_ternaryQ : TreeN := TreeN.succ (TreeN.succ TreeN.one)

def p55H_layerAmplitude (n : TreeN) : TreeN → QStar :=
  omegaTernaryCorrectionAmplitude
    (eps (K := QStar) (TreeN.succ (TreeN.succ (TreeN.succ n))))

def p55H_layerPot (n : TreeN) : FinPot p55H_ternaryQ :=
  omegaHaarBlockPotSum (natCast_pos (TreeN.zero_lt_succ _))
    (fun _ => p55H_layerAmplitude n)
    (mapL omegaBinaryIntoTernary (omegaSectorWords (TreeN.succ TreeN.one) n))

def p55H_constantPot : FinPot p55H_ternaryQ :=
  omegaCylinderCodePot (natCast_pos (TreeN.zero_lt_succ _))
    (omegaHaarConstantCode p55H_ternaryQ
      (eps (K := QStar) (TreeN.succ (TreeN.succ TreeN.zero))))

def p55H_trunc : TreeN → FinPot p55H_ternaryQ
  | [] => p55H_constantPot
  | _ :: n => (p55H_trunc n).add (p55H_layerPot n)

theorem p55H_trunc_zero : p55H_trunc TreeN.zero = p55H_constantPot := rfl

theorem p55H_trunc_step (n : TreeN) :
    p55H_trunc (TreeN.succ n) = (p55H_trunc n).add (p55H_layerPot n) := rfl

theorem p55H_layerAmplitude_balanced (n : TreeN) :
    FinSum.sumC p55H_ternaryQ (fun c => p55H_layerAmplitude n c.idx) = 𝟘 := by
  exact omegaTernaryCorrectionAmplitude_balanced _

theorem p55H_layerPot_values (n : TreeN) (w : Word (Child p55H_ternaryQ)) :
    (p55H_layerPot n).fn w =
      sumL (mapL omegaBinaryIntoTernary (omegaSectorWords (TreeN.succ TreeN.one) n))
        (fun u => omegaHaarBlockValue u (p55H_layerAmplitude n) w) := by
  unfold p55H_layerPot
  exact omegaHaarBlockPotSum_values
    (natCast_pos (TreeN.zero_lt_succ _))
    (fun _ => p55H_layerAmplitude n)
    (mapL omegaBinaryIntoTernary (omegaSectorWords (TreeN.succ TreeN.one) n))
    (fun _ _ => p55H_layerAmplitude_balanced n) w

theorem p55H_layerPot_balanced (n : TreeN) :
    OmegaHaarFiniteBalanced (p55H_layerPot n) := by
  let hq : (𝟘 : QStar) < natCast p55H_ternaryQ := natCast_pos (TreeN.zero_lt_succ _)
  let A := fun _ : Word (Child p55H_ternaryQ) => p55H_layerAmplitude n
  have h (L : List (Word (Child p55H_ternaryQ))) :
      OmegaHaarFiniteBalanced (omegaHaarBlockPotSum hq A L) := by
    induction L with
    | nil =>
      exact omegaHaarFiniteBalanced_zero _
    | cons u L ih =>
      change OmegaHaarFiniteBalanced
        ((omegaCylinderCodePot hq (omegaHaarBlockCode u (A u))).add
          (omegaHaarBlockPotSum hq A L))
      exact omegaHaarFiniteBalanced_add _ _ (omegaHaarWordPot_balanced _) ih
  exact h _

theorem p55H_constantPot_balanced :
    OmegaHaarFiniteBalanced p55H_constantPot :=
  omegaHaarWordPot_balanced _

theorem p55H_trunc_balanced (n : TreeN) :
    OmegaHaarFiniteBalanced (p55H_trunc n) := by
  induction n with
  | nil => exact p55H_constantPot_balanced
  | cons c n ih =>
    cases c
    exact omegaHaarFiniteBalanced_add _ _ ih (p55H_layerPot_balanced n)

theorem p55H_trunc_balance_fixed (n : TreeN) :
    FinPot.Eqv (omegaHaarBalancePot (p55H_trunc n)) (p55H_trunc n) :=
  omegaHaarBalancePot_fixed _ (p55H_trunc_balanced n)

def P55HFormTailBound : Prop :=
  ∀ i j : TreeN, TreeN.PathLE i j →
    (omegaHaarStageForm TreeN.one).sq
      ((p55H_trunc j).sub (p55H_trunc i)) ≤ eps (K := QStar) i

theorem p55H_trunc_cauchy (ht : P55HFormTailBound)
    (k i j : TreeN) (hi : TreeN.PathLE (k+k) i)
    (hj : TreeN.PathLE (k+k) j) :
    (omegaHaarStageForm TreeN.one).sq
      ((p55H_trunc i).sub (p55H_trunc j)) ≤
      eps (K := QStar) k * eps k := by
  rw [← eps_add (K := QStar) k k]
  cases TreeN.le_or_lt i j with
  | inl hij =>
    rw [(omegaHaarStageForm TreeN.one).sq_sub_comm]
    exact TOField.le_trans (ht i j hij) (eps_le_eps hi)
  | inr hji =>
    exact TOField.le_trans (ht j i (TreeN.le_of_lt hji)) (eps_le_eps hj)

def p55H_MC (ht : P55HFormTailBound) : MC (omegaHaarStageForm TreeN.one) where
  seq := p55H_trunc
  mod := fun k => k+k
  cauchy := p55H_trunc_cauchy ht

def p55H_stage (ht : P55HFormTailBound) : OmegaHaarBalancedStage TreeN.one :=
  ⟨cls (p55H_MC ht), by
    apply (cls_eq_iff _ _).mpr
    intro k
    refine ⟨TreeN.zero, fun n _ => ?_⟩
    change (omegaHaarStageForm TreeN.one).sq
      ((omegaHaarBalancePot (p55H_trunc n)).sub (p55H_trunc n)) ≤
      eps k * eps k
    have he : FinPot.Eqv
        ((omegaHaarBalancePot (p55H_trunc n)).sub (p55H_trunc n))
        ((p55H_trunc n).sub (p55H_trunc n)) := by
      intro w
      change (omegaHaarBalancePot (p55H_trunc n)).fn w +
        -(p55H_trunc n).fn w = _
      rw [p55H_trunc_balance_fixed n w]
      rfl
    rw [(omegaHaarStageForm TreeN.one).sq_congr he,
      (omegaHaarStageForm TreeN.one).sq_sub_self]
    exact Energy.epsq_nonneg' k⟩

end Rootless
end LocalStar

#print axioms LocalStar.Rootless.p55H_trunc_zero
#print axioms LocalStar.Rootless.p55H_trunc_step
#print axioms LocalStar.Rootless.p55H_layerAmplitude_balanced
#print axioms LocalStar.Rootless.p55H_layerPot_values
#print axioms LocalStar.Rootless.p55H_layerPot_balanced
#print axioms LocalStar.Rootless.p55H_constantPot_balanced
#print axioms LocalStar.Rootless.p55H_trunc_balanced
#print axioms LocalStar.Rootless.p55H_trunc_balance_fixed
#print axioms LocalStar.Rootless.p55H_trunc_cauchy
#print axioms LocalStar.Rootless.p55H_stage
