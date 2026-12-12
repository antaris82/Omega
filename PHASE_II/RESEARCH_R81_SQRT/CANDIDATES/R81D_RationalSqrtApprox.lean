import ConsolidatedR81.SqrtBracketHolder
import LocalStar.ScalarStrength

/-! R81D — Falsifizierbare Lean-Kandidaten, NICHT kernelgeprüft.
Verwendet bestehendes Scalar.clampQ aus LocalStar.ScalarStrength; keine zweite Abschneideoperation.
Der erste Abschnitt ist Schritt 1 des Bauplans; der zweite gibt die rationale
Cauchy-Folge samt Quadratidentität (auch r=0) an. Quotientenunabhängigkeit für
beliebige TreeR-Eingaben wird hier ausdrücklich NICHT behauptet. -/

open CSR CRing TField TOField ListOps TreeR
open TreeN (PathLE PathLT succ)

namespace LocalStar
namespace Rootless

/-- Die bereits vorhandene rationale Intervallabschneidung, auf [0,1] spezialisiert. -/
def r81D_clamp01 (q : QStar) : QStar :=
  Scalar.clampQ (𝟘 : QStar) 𝟙 q

/-- Der beschnittene Wert liegt konstruktiv in [0,1]. -/
theorem r81D_clamp01_range (q : QStar) :
    𝟘 ≤ r81D_clamp01 q ∧ r81D_clamp01 q ≤ 𝟙 := by
  have h : (𝟘 : QStar) ≤ 𝟙 := zero_le_one (K := QStar)
  exact ⟨Scalar.clampQ_ge h q, Scalar.clampQ_le h q⟩

/-- Die benötigte 1-Lipschitz-Abschätzung ist bereits Scalar.abs_clampQ_sub. -/
theorem r81D_clamp01_lipschitz (a b : QStar) :
    abs (r81D_clamp01 a + -r81D_clamp01 b) ≤ abs (a + -b) := by
  exact Scalar.abs_clampQ_sub (zero_le_one (K := QStar)) a b

/-- Totale rationale Näherung, einschließlich negativer Argumente nach Abschneidung. -/
def r81D_sqrtApprox (q : QStar) (n : TreeN) : QStar :=
  (r172RootBracket (r81D_clamp01 q) n).1

/-- Hölder-Abschätzung der Funktion q ↦ sqrtApprox(q,n), quadratischer Eingangsmodulus. -/
theorem r81D_sqrtApprox_holder (a b d : QStar) (hd : 𝟘 ≤ d)
    (hab : abs (a + -b) ≤ d * d) (n : TreeN) :
    abs (r81D_sqrtApprox a n + -r81D_sqrtApprox b n) ≤ eps n + d := by
  obtain ⟨ha0,ha1⟩ := r81D_clamp01_range a
  obtain ⟨hb0,hb1⟩ := r81D_clamp01_range b
  exact r81C_bracket_holder (r81D_clamp01 a) (r81D_clamp01 b)
    ha0 ha1 hb0 hb1 d hd
    (le_trans (r81D_clamp01_lipschitz a b) hab) n

/-- Die G632-Fehlerschranke benötigt für 0 ≤ r ≤ 1 keine strikte Positivität. -/
theorem r81D_root_squareError (r : QStar) (h0 : 𝟘 ≤ r) (h1 : r ≤ 𝟙) (n : TreeN) :
    abs ((r172RootBracket r n).1 * (r172RootBracket r n).1 + -r) ≤ eps n + eps n := by
  obtain ⟨hlo,hle,hhi,hsl,hsh,hw⟩ := r81C_bracket_inv r h0 h1 n
  let x := (r172RootBracket r n).1
  let y := (r172RootBracket r n).2
  have hx : 𝟘 ≤ x := le_trans h0 hlo
  have hy : 𝟘 ≤ y := le_trans hx hle
  have hs : 𝟘 ≤ y+x := TOField.zero_le_of_nonneg
    (TOField.nonneg_add _ _ (TOField.nonneg_of_zero_le hy) (TOField.nonneg_of_zero_le hx))
  have hd : (𝟘 : QStar) ≤ y + -x := TOField.zero_le_of_nonneg hle
  have hsum : y+x ≤ 𝟙+𝟙 := add_le_add hhi (le_trans hle hhi)
  have herr : (y+x)*(y + -x) ≤ (𝟙+𝟙)*eps n := mul_le_mul hs hsum hd hw
  rw [omegaQ_diff_squares,right_distrib] at herr
  simp only [one_mul] at herr
  change abs (x*x + -r) ≤ eps n + eps n
  have hpos : (𝟘 : QStar) ≤ r + -(x*x) := TOField.zero_le_of_nonneg hsl
  rw [abs_sub_comm,abs_of_zero_le hpos]
  exact le_trans (add_le_add_right (-(x*x)) hsh) herr

/-- Quadratfehler für alle rationalen Eingaben nach Abschneiden. -/
theorem r81D_sqrtApprox_squareError (q : QStar) (n : TreeN) :
    abs (r81D_sqrtApprox q n * r81D_sqrtApprox q n + -r81D_clamp01 q)
      ≤ eps n + eps n := by
  obtain ⟨h0,h1⟩ := r81D_clamp01_range q
  exact r81D_root_squareError (r81D_clamp01 q) h0 h1 n

/-- Untere Bisektionsschranken wachsen (einschließlich r=0). -/
theorem r81D_root_lo_step (r : QStar) (h0 : 𝟘 ≤ r) (h1 : r ≤ 𝟙) (n : TreeN) :
    (r172RootBracket r n).1 ≤ (r172RootBracket r (succ n)).1 :=
  (r172RootBracketStep_spec r n _ (r81C_bracket_inv r h0 h1 n)).2.1

/-- Obere Bisektionsschranken fallen (einschließlich r=0). -/
theorem r81D_root_hi_step (r : QStar) (h0 : 𝟘 ≤ r) (h1 : r ≤ 𝟙) (n : TreeN) :
    (r172RootBracket r (succ n)).2 ≤ (r172RootBracket r n).2 :=
  (r172RootBracketStep_spec r n _ (r81C_bracket_inv r h0 h1 n)).2.2

/-- Cauchy-Fenster der unteren Bisektionsschranke. -/
theorem r81D_root_window (r : QStar) (h0 : 𝟘 ≤ r) (h1 : r ≤ 𝟙)
    {n m : TreeN} (hnm : PathLE n m) :
    𝟘 ≤ (r172RootBracket r m).1 + -(r172RootBracket r n).1 ∧
    (r172RootBracket r m).1 + -(r172RootBracket r n).1 ≤ eps n := by
  obtain ⟨j,hj⟩ := TreeN.exists_of_le hnm
  rw [hj]
  have hlo := omegaQ_mono_of_step (fun i => (r172RootBracket r i).1)
    (r81D_root_lo_step r h0 h1) n j
  have hneg := omegaQ_mono_of_step (fun i => -(r172RootBracket r i).2)
    (fun i => neg_le_neg (r81D_root_hi_step r h0 h1 i)) n j
  have hhi := neg_le_neg hneg
  rw [neg_neg,neg_neg] at hhi
  have hb := le_trans (r81C_bracket_inv r h0 h1 (n+j)).2.1 hhi
  exact ⟨TOField.zero_le_of_nonneg hlo,
    le_trans (add_le_add_right (-(r172RootBracket r n).1) hb)
      (r81C_bracket_inv r h0 h1 n).2.2.2.2.2⟩

/-- Gleichmäßig reguläre rationale Bisektionsfolge auch für r = 0. -/
theorem r81D_root_regular (r : QStar) (h0 : 𝟘 ≤ r) (h1 : r ≤ 𝟙) :
    IsRegular (fun n => (r172RootBracket r n).1) := by
  intro m n
  cases TreeN.le_or_lt m n with
  | inl hmn =>
    obtain ⟨hzero,hone⟩ := r81D_root_window r h0 h1 hmn
    rw [abs_sub_comm,abs_of_zero_le hzero]
    exact le_trans hone (le_add_of_nonneg_right (eps_nonneg n))
  | inr hnm =>
    obtain ⟨hzero,hone⟩ := r81D_root_window r h0 h1 (TreeN.le_of_lt hnm)
    rw [abs_of_zero_le hzero,add_comm (eps (K := QStar) m)]
    exact le_trans hone (le_add_of_nonneg_right (eps_nonneg m))

/-- Die rationale Bisektionsfolge ist ein explizites CSeq-Datum. -/
def r81D_rootCSeq (r : QStar) (h0 : 𝟘 ≤ r) (h1 : r ≤ 𝟙) : CSeq QStar :=
  ⟨fun n => (r172RootBracket r n).1, succ,
    isModulus_of_isRegular (r81D_root_regular r h0 h1)⟩

/-- Die explizite rationale Wurzel erfüllt die Quadratidentität in TreeR, auch bei r=0. -/
theorem r81D_rootUnit_square (r : QStar) (h0 : 𝟘 ≤ r) (h1 : r ≤ 𝟙) :
    mkR (r81D_rootCSeq r h0 h1) * mkR (r81D_rootCSeq r h0 h1) = TreeR.ofQ r := by
  change mkR (mulSeq (r81D_rootCSeq r h0 h1) (r81D_rootCSeq r h0 h1)) = mkR (constSeq r)
  apply mkR_sound
  intro k
  refine ⟨succ k,?_⟩
  intro n hn
  change abs ((r172RootBracket r n).1*(r172RootBracket r n).1 + -r) ≤ eps k
  exact le_trans (r81D_root_squareError r h0 h1 n) (eps_add_eps_le_of_le hn hn)

-- R81D does NOT assert a total sqrt on TreeR.
-- Pending step 2: representative-independent CSeq-valued lift from TreeR to TreeR.

end Rootless
end LocalStar

#print axioms LocalStar.Rootless.r81D_clamp01_range
#print axioms LocalStar.Rootless.r81D_clamp01_lipschitz
#print axioms LocalStar.Rootless.r81D_sqrtApprox_holder
#print axioms LocalStar.Rootless.r81D_root_squareError
#print axioms LocalStar.Rootless.r81D_sqrtApprox_squareError
#print axioms LocalStar.Rootless.r81D_root_lo_step
#print axioms LocalStar.Rootless.r81D_root_hi_step
#print axioms LocalStar.Rootless.r81D_root_window
#print axioms LocalStar.Rootless.r81D_root_regular
#print axioms LocalStar.Rootless.r81D_rootUnit_square
