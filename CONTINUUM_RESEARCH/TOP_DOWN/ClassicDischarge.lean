import Phase3_0091.GradientComparison

namespace LocalStar.Rootless

theorem p3co_classical_lpo : TreeR.LPO := by
  intro f
  cases Classical.em (∃ n, f n = true) with
  | inl h => exact Or.inl h
  | inr h =>
    apply Or.inr
    intro n
    cases hn : f n with
    | false => rfl
    | true => exact False.elim (h ⟨n,hn⟩)

theorem p3co_classical_choiceNN : TreeR.ChoiceNN := by
  intro P h
  exact ⟨fun k => Classical.choose (h k),fun k => Classical.choose_spec (h k)⟩

theorem p3co_classical_named_gradient_surjective (p : OmegaNode TreeN.zero) :
    Function.Surjective (p3coNamedGradient p) :=
  p3co_named_gradient_surjective_of_lpo_choice p3co_classical_lpo p3co_classical_choiceNN p

noncomputable def p3coClassicalNamedPreimage (p : OmegaNode TreeN.zero) (g : r29SquareGradient) :
    OmegaHaarNamedEnergyCompletion p := Classical.choose (p3co_classical_named_gradient_surjective p g)

theorem p3co_classical_named_preimage_right (p : OmegaNode TreeN.zero) (g : r29SquareGradient) :
    p3coNamedGradient p (p3coClassicalNamedPreimage p g) = g :=
  Classical.choose_spec (p3co_classical_named_gradient_surjective p g)

theorem p3co_classical_named_preimage_left (p : OmegaNode TreeN.zero) (X : OmegaHaarNamedEnergyCompletion p) :
    p3coClassicalNamedPreimage p (p3coNamedGradient p X) = X :=
  p3co_named_gradient_injective p (p3co_classical_named_preimage_right p (p3coNamedGradient p X))

end LocalStar.Rootless

#print axioms LocalStar.Rootless.p3co_classical_lpo
#print axioms LocalStar.Rootless.p3co_classical_choiceNN
#print axioms LocalStar.Rootless.p3co_classical_named_gradient_surjective
#print axioms LocalStar.Rootless.p3coClassicalNamedPreimage
#print axioms LocalStar.Rootless.p3co_classical_named_preimage_right
#print axioms LocalStar.Rootless.p3co_classical_named_preimage_left
