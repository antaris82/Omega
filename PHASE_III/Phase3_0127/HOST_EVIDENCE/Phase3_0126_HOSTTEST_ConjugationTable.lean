import Phase3_0126.SpinHamilton

/-! Host test (Claude, 3.0126). Completes the visible-response / Hamilton-conjugation dictionary:
1. conjugation by a Hamilton lift forgets the central sign (all 4 visible classes);
2. the conjugation table for the product class AB;
3. for every one of the 8 lifted units, the visible response action on the marked frame equals
   conjugation by its Hamilton lift (generators A, B are the delivered theorems). -/

open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless
open Energy

theorem p3ebHost_conj_sign (a b : Bool) (x : R175Coordinates) :
    p3ebHamiltonConj (a,b,true) x = p3ebHamiltonConj (a,b,false) x := by
  cases x
  cases a <;> cases b <;>
  simp only [p3ebHamiltonConj,p3ebHamiltonLift,r175FromHamilton,r175ToHamilton,Quat.hmulS,Quat.conjH,
    Zorn.dot3,Zorn.crs,zero_mul,mul_zero,one_mul,mul_one,zero_add,add_zero,neg_zero,neg_mul,mul_neg,neg_neg]

theorem p3ebHost_conj_AB (x : R175Coordinates) :
    p3ebHamiltonConj (true,true,false) x = ⟨x.y1,-x.y2,x.y3,-x.y4⟩ := by
  cases x
  simp only [p3ebHamiltonConj,p3ebHamiltonLift,r175FromHamilton,r175ToHamilton,Quat.hmulS,Quat.conjH,
    Zorn.dot3,Zorn.crs,zero_mul,mul_zero,one_mul,mul_one,zero_add,add_zero,neg_zero,neg_mul,mul_neg,neg_neg]

theorem p3ebHost_conj_one (x : R175Coordinates) : p3ebHamiltonConj (false,false,false) x = x := by
  cases x
  simp only [p3ebHamiltonConj,p3ebHamiltonLift,r175FromHamilton,r175ToHamilton,Quat.hmulS,Quat.conjH,
    Zorn.dot3,Zorn.crs,zero_mul,mul_zero,one_mul,mul_one,zero_add,add_zero,neg_zero]

theorem p3ebHost_conj_AB_comp (x : R175Coordinates) :
    p3ebHamiltonConj (true,true,false) x =
      p3ebHamiltonConj (true,false,false) (p3ebHamiltonConj (false,true,false) x) := by
  rw [p3ebHost_conj_AB,p3eb_hamilton_conj_B,p3eb_hamilton_conj_A]
  simp only [neg_neg]

section
variable (o : OmegaNode TreeN.zero) (b : TreeN) (c : Child (r248Arity b)) (ρ : R248Word b)

theorem p3ebHost_response_hamilton_all (q : ResponseSpinFixture.Unit) (x : R175Coordinates) :
    p3ebVisibleAct o b (c::ρ) (ResponseSpinFixture.visible q) (r175Embed o (p3fFrame4 o b c ρ) x) =
      r175Embed o (p3fFrame4 o b c ρ) (p3ebHamiltonConj q x) := by
  obtain ⟨u,v,s⟩ := q
  have hs : p3ebHamiltonConj (u,v,s) x = p3ebHamiltonConj (u,v,false) x := by
    cases s
    · rfl
    · exact p3ebHost_conj_sign u v x
  rw [hs]
  cases u <;> cases v
  · rw [p3ebHost_conj_one]; rfl
  · exact p3eb_response_hamilton_B o b c ρ x
  · exact p3eb_response_hamilton_A o b c ρ x
  · rw [p3ebHost_conj_AB_comp,← p3eb_response_hamilton_A o b c ρ,← p3eb_response_hamilton_B o b c ρ]; rfl

end
end LocalStar.Rootless

#print axioms LocalStar.Rootless.p3ebHost_conj_sign
#print axioms LocalStar.Rootless.p3ebHost_conj_AB
#print axioms LocalStar.Rootless.p3ebHost_conj_one
#print axioms LocalStar.Rootless.p3ebHost_conj_AB_comp
#print axioms LocalStar.Rootless.p3ebHost_response_hamilton_all
