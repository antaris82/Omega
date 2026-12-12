import Phase3_0148.CoreNetworkLaws

/-!
Host test lemmas (Claude, review of Phase 3.0148). Not a production module.
On a same-stage node core C_b(u), every same-stage sector projection acts as 0 or 1 and
every same-stage primitive reflection acts as +1 or -1 (pairing form). Hence same-stage
reflection words act on each core by a sign only: no transitions and no dynamics inside a core.
-/

open CSR CRing TreeR
namespace LocalStar.Rootless
open Energy

local notation "N" => OmegaNode TreeN.zero
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "P" => omegaHaarCompletion_reminimize
local notation "Z" => omegaHaarCompletion_zero
local notation "A" => OmegaHaarAnchorIndex.mk
local notation "S" => omegaStep TreeN.zero
local notation "C" => p3netNodeCore
local notation "F" => omegaHaarCompletion_reflection
local notation "ip" => omegaHaarCompletion_pair

theorem p3faHost_reach_first (u : N) (q : TreeN) (v : N)
    (h : OmegaSelectedWordReach TreeN.zero u q v) :
    v = u ∨ ∃ c : Child q, OmegaSelectedWordReach TreeN.zero (S u c.idx) q v := by
  induction h with
  | origin => exact Or.inl rfl
  | next w hw c ih =>
    right
    rcases ih with he | ⟨c', hc'⟩
    · subst he
      exact ⟨c, .origin⟩
    · exact ⟨c', .next w hc' c⟩

theorem p3faHost_core_projection_dichotomy (p u v : N) (b : TreeN) (x : H p)
    (hx : C p u b x = x) : P p (A v b) x = x ∨ P p (A v b) x = Z p := by
  obtain ⟨hp,hc⟩ := (p3net_node_core_iff p u b x).mp hx
  rcases r251_reach_or_not u v (r248Arity b) with h | h
  · rcases p3faHost_reach_first u (r248Arity b) v h with he | ⟨c,hcv⟩
    · subst he
      exact Or.inl hp
    · right
      have hle : OmegaHaarAnchorLE (A v b) (A (S u c.idx) b) := ⟨TreeN.le_refl _,hcv⟩
      rw [← omegaHaarCompletion_reminimize_nested_down p _ _ hle x,hc c,
        omegaHaarCompletion_reminimize_zero]
  · rcases r251_reach_or_not v u (r248Arity b) with h' | h'
    · left
      have hle : OmegaHaarAnchorLE (A u b) (A v b) := ⟨TreeN.le_refl _,h'⟩
      rw [← hp,omegaHaarCompletion_reminimize_nested_up p _ _ hle x]
    · right
      rw [← hp,omegaHaarCompletion_reminimize_disjoint_zero _ _ _ _
        (r251_disjoint_of_no_reach (A v b) (A u b) h' h)]

theorem p3faHost_core_reflection_sign (p u v : N) (b : TreeN) (x : H p)
    (hx : C p u b x = x) :
    (∀ y : H p, ip p y (F p (A v b) x) = ip p y x) ∨
      (∀ y : H p, ip p y (F p (A v b) x) = -ip p y x) := by
  rcases p3faHost_core_projection_dichotomy p u v b x hx with h | h
  · left
    intro y
    unfold omegaHaarCompletion_reflection
    rw [omegaHaarCompletion_pair_difference_right,omegaHaarCompletion_pair_scale_right,h,
      omegaRealTwo_mul_eq_add,add_assoc,add_neg_cancel,add_zero]
  · right
    intro y
    unfold omegaHaarCompletion_reflection
    rw [omegaHaarCompletion_pair_difference_right,omegaHaarCompletion_pair_scale_right,h,
      omegaHaarCompletion_pair_zero_right,mul_zero,zero_add]

end LocalStar.Rootless

#print axioms LocalStar.Rootless.p3faHost_reach_first
#print axioms LocalStar.Rootless.p3faHost_core_projection_dichotomy
#print axioms LocalStar.Rootless.p3faHost_core_reflection_sign
