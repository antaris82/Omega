import ConsolidatedR51.SignedFiveCycle

open CSR CRing TField TOField FinSum

namespace LocalStar.Rootless.R53

/-- The sign on the parent coordinate is precisely what changes the
permutation representation of the shell into the signed five-cycle. -/
def toFive (z : Option (Child four) → QStar) : R51.FiveQ :=
  (-z none, z (some q1), z (some q2), z (some q3), z (some q4))

def embed (a : Child four → QStar) : R51.FiveQ :=
  toFive (Shell.shellZ a)

theorem toFive_pair (z w : Option (Child four) → QStar) :
    R51.coordPair (toFive z) (toFive w) = Shell.odot z w := by
  change (-z none) * (-w none) +
    (z (some q1) * w (some q1) +
      (z (some q2) * w (some q2) +
        (z (some q3) * w (some q3) + z (some q4) * w (some q4)))) =
    z none * w none +
      (𝟘 + z (some q1) * w (some q1) + z (some q2) * w (some q2) +
        z (some q3) * w (some q3) + z (some q4) * w (some q4))
  simp only [neg_mul_neg, zero_add, add_assoc]

theorem embed_gram (a b : Child four → QStar) :
    R51.coordPair (embed a) (embed b) = Shell.gramQuad a b := by
  unfold embed
  rw [toFive_pair, Shell.odot_shellZ]

theorem toFive_cox (z : Option (Child four) → QStar) :
    R51.signedCycle (toFive z) = toFive (Shell.cox z) := by
  apply Prod.ext
  · change -(z (some q4)) = -(Shell.cox z none)
    simp only [Shell.cox_apply, show Shell.cyc5rev none = some q4 from by decide]
  · apply Prod.ext
    · change -(-z none) = Shell.cox z (some q1)
      simp only [Shell.cox_apply, show Shell.cyc5rev (some q1) = none from by decide, neg_neg]
    · apply Prod.ext
      · change z (some q1) = Shell.cox z (some q2)
        simp only [Shell.cox_apply, show Shell.cyc5rev (some q2) = some q1 from by decide]
      · apply Prod.ext
        · change z (some q2) = Shell.cox z (some q3)
          simp only [Shell.cox_apply, show Shell.cyc5rev (some q3) = some q2 from by decide]
        · change z (some q3) = Shell.cox z (some q4)
          simp only [Shell.cox_apply, show Shell.cyc5rev (some q4) = some q3 from by decide]

theorem embed_intertwines_coxeter (a : Child four → QStar) :
    R51.signedCycle (embed a) = embed (Cliff.coxF a) := by
  unfold embed
  rw [toFive_cox, Cliff.shellZ_coxF]

theorem embed_coxeter_isometry (a b : Child four → QStar) :
    Shell.gramQuad (Cliff.coxF a) (Cliff.coxF b) = Shell.gramQuad a b := by
  calc
    _ = R51.coordPair (embed (Cliff.coxF a)) (embed (Cliff.coxF b)) :=
      (embed_gram _ _).symm
    _ = R51.coordPair (R51.signedCycle (embed a)) (R51.signedCycle (embed b)) := by
      rw [embed_intertwines_coxeter, embed_intertwines_coxeter]
    _ = R51.coordPair (embed a) (embed b) :=
      R51.signedCycle_preserves_coordPair _ _
    _ = Shell.gramQuad a b := embed_gram _ _

end LocalStar.Rootless.R53

#print axioms LocalStar.Rootless.R53.toFive_pair
#print axioms LocalStar.Rootless.R53.embed_gram
#print axioms LocalStar.Rootless.R53.toFive_cox
#print axioms LocalStar.Rootless.R53.embed_intertwines_coxeter
#print axioms LocalStar.Rootless.R53.embed_coxeter_isometry
