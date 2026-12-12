import ConsolidatedRun2.B03_CoxeterShell

open CSR CRing TField TOField

namespace LocalStar.Cliff

/-- A syntactically closed joint statement of the already proved fifth/tenth
Clifford-power identities, fifth Coxeter return, and actual conjugation action.
This is not the yet-unproved group-level double-cover theorem. -/
theorem r50CoxeterCliffordJoint (a : Child four → QStar) :
    upow n5 = LS.scal (-𝟙) ∧
    upow n10 = LS.one ∧
    coxF (coxF (coxF (coxF (coxF a)))) = a ∧
    LS.mul (LS.mul uS (phi a)) (uPow9 𝟘 𝟙 Quat.h2) = phi (coxF a) := by
  exact ⟨upow_five, upow_ten, LocalStar.Run2B03.coxeterFifth a, conj_phi a⟩

/-- The sign-changed Clifford representative has fifth power one.
No global group extension or canonical lift choice follows. -/
theorem r50OppositeLiftFifth : nupow n5 = LS.one := nupow_five

end LocalStar.Cliff

#print axioms LocalStar.Cliff.r50CoxeterCliffordJoint
#print axioms LocalStar.Cliff.r50OppositeLiftFifth
