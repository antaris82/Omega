import Phase3_0125.QuaternionFixture

/-! Host test (Claude, 3.0125): the hypothesis `h1` of `no_unit_preserving_lift` is redundant.
A multiplicative section automatically sends the visible unit to `one`, because `s one`
is idempotent and the only idempotent of the 8-element group is `one`. -/

namespace ResponseSpinFixture

theorem p3eaHost_idem_eq_one (q : Unit) (h : mul q q = q) : q = one := by
  obtain ⟨a,b,c⟩ := q
  cases a <;> cases b <;> cases c <;> first | rfl | (exact absurd h (by decide))

theorem p3eaHost_no_multiplicative_section (s : Visible → Unit)
    (hs : ∀ x, visible (s x) = x)
    (hm : ∀ x y, s (vMul x y) = mul (s x) (s y)) : False :=
  no_unit_preserving_lift s hs
    (p3eaHost_idem_eq_one _ (by have h := hm (visible one) (visible one); exact h.symm)) hm

end ResponseSpinFixture

#print axioms ResponseSpinFixture.p3eaHost_idem_eq_one
#print axioms ResponseSpinFixture.p3eaHost_no_multiplicative_section
