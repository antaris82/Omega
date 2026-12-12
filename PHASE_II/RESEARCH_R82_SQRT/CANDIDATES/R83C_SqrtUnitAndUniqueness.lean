import ConsolidatedR82.SqrtOnTreeR
import ConsolidatedR67.HaarCompletenessSandwich

/-! R83C: Kleiner Host-Prüfkandidat. Keine Behauptung eines bereits geprüften Beweises.
Die Fixpunkteigenschaft der bestehenden Scalar.clampR wird aus der Dichte der
rationalen Vergleichspunkte und den vorhandenen Schrankenlemmas abgeleitet.
Die Eindeutigkeit wiederverwendet ausdrücklich r67C_le_of_sq_le. -/

open CSR CRing TField TOField TreeR

namespace LocalStar
namespace Rootless

/-- Im konstruktiven reellen Einheitsintervall ist die vorhandene Abschneidung die Identität. -/
theorem r83C_clamp01_fixed (x : TreeR QStar)
    (hx0 : (𝟘 : TreeR QStar) ≤ x) (hx1 : x ≤ 𝟙) :
    Scalar.clampR (zero_le_one (K := QStar)) x = x := by
  have hp : (𝟘 : QStar) ≤ 𝟙 := zero_le_one (K := QStar)
  apply TreeR.le_antisymm
  · apply TreeR.le_of_not_lt
    intro h
    obtain ⟨q, hxq, hqc⟩ := TreeR.exists_rat_between h
    have hq0 : (𝟘 : QStar) ≤ q := by
      apply TreeR.le_of_ofQ_le
      exact TreeR.le_trans hx0 (TreeR.le_of_lt hxq)
    have hc := Scalar.clampR_le_of hp hq0 (TreeR.le_of_lt hxq)
    exact (TreeR.not_lt_of_le hc) hqc
  · apply TreeR.le_of_not_lt
    intro h
    obtain ⟨q, hcq, hqx⟩ := TreeR.exists_rat_between h
    have hq1 : q ≤ (𝟙 : QStar) := by
      apply TreeR.le_of_ofQ_le
      exact TreeR.le_trans (TreeR.le_of_lt hqx) hx1
    have hc := Scalar.le_clampR_of hp hq1 (TreeR.le_of_lt hqx)
    exact (TreeR.not_lt_of_le hc) hcq

/-- Die R82C-Wurzel erfüllt nun im Einheitsintervall die ungeklammerte Quadratidentität. -/
theorem r83C_sqrt01_square_on_unit (x : TreeR QStar)
    (hx0 : (𝟘 : TreeR QStar) ≤ x) (hx1 : x ≤ 𝟙) :
    r82C_sqrt01R x * r82C_sqrt01R x = x := by
  rw [r82C_sqrt01R_square, r83C_clamp01_fixed x hx0 hx1]

/-- Nichtnegative Quadratwurzeln sind eindeutig; vorhandenes R67C-Quadratvergleichslemma. -/
theorem r83C_nonneg_square_root_unique (s t : TreeR QStar)
    (hs : (𝟘 : TreeR QStar) ≤ s) (ht : (𝟘 : TreeR QStar) ≤ t)
    (heq : s * s = t * t) : s = t := by
  apply TreeR.le_antisymm
  · apply r67C_le_of_sq_le s t ht
    rw [heq]
    exact TreeR.le_refl _
  · apply r67C_le_of_sq_le t s hs
    rw [← heq]
    exact TreeR.le_refl _

/-- Die Wurzel in [0,1] ist die eindeutig bestimmte nichtnegative Lösung. -/
theorem r83C_sqrt01_characterization (x s : TreeR QStar)
    (hx0 : (𝟘 : TreeR QStar) ≤ x) (hx1 : x ≤ 𝟙)
    (hs : (𝟘 : TreeR QStar) ≤ s) (h2 : s * s = x) :
    s = r82C_sqrt01R x := by
  apply r83C_nonneg_square_root_unique s (r82C_sqrt01R x) hs
    (r82C_sqrt01R_nonneg x)
  rw [h2, r83C_sqrt01_square_on_unit x hx0 hx1]

#print axioms LocalStar.Rootless.r83C_clamp01_fixed
#print axioms LocalStar.Rootless.r83C_sqrt01_square_on_unit
#print axioms LocalStar.Rootless.r83C_nonneg_square_root_unique
#print axioms LocalStar.Rootless.r83C_sqrt01_characterization
