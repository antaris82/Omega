import ConsolidatedR87.MetricComplexRoot

open CSR CRing TField TOField ListOps TreeR
namespace LocalStar
namespace Rootless

/-! R88 Forschungsbeweis – kandidatisch, NICHT kernelgeprüft.
Die geklärte, kleinste Brücke ist punktweise und erfordert keine neue Vollständigkeit.
Die dyadische Folgerung benutzt eps_add und TreeR.ofQ_mul. -/

/-- Punktweise Energietoleranz ⇔ normmetrische Toleranz zum Quadrat (δ ≥ 0). -/
theorem r88C_metric_sq_threshold (p : OmegaNode TreeN.zero)
    (A B : OmegaHaarNamedEnergyCompletion p) (δ : TreeR QStar)
    (hδ : (𝟘 : TreeR QStar) ≤ δ) :
    r86C_haarDist p A B ≤ δ ↔ r73HaarSqDist p A B ≤ δ * δ := by
  constructor
  · intro h
    rw [← r86C_haarDist_square p A B]
    have hsum : (𝟘 : TreeR QStar) ≤ δ + r86C_haarDist p A B := by
      have := TreeR.add_le_add hδ (r86C_haarDist_nonneg p A B)
      rw [add_zero] at this
      exact this
    have hp := r84C_mul_nonneg hsum (r87C_nonneg_of_le h)
    rw [r87C_idDiff, TreeR.le_def, neg_zero, add_zero] at hp
    rw [TreeR.le_def]
    exact hp
  · intro h
    apply r67C_le_of_sq_le _ _ hδ
    rw [r86C_haarDist_square p A B]
    exact h

/-- Exakter dyadischer Schwellwertvergleich, ohne Wurzelapproximation. -/
theorem r88C_metric_dyadic_threshold (p : OmegaNode TreeN.zero)
    (A B : OmegaHaarNamedEnergyCompletion p) (k : TreeN) :
    r86C_haarDist p A B ≤ TreeR.ofQ (eps (K := QStar) k) ↔
    r73HaarSqDist p A B ≤ TreeR.ofQ (eps (K := QStar) (k + k)) := by
  have h := r88C_metric_sq_threshold p A B (TreeR.ofQ (eps (K := QStar) k))
    (TreeR.ofQ_le_ofQ (eps_nonneg k))
  rw [eps_add, TreeR.ofQ_mul]
  exact h

end Rootless
end LocalStar

#print axioms LocalStar.Rootless.r88C_metric_sq_threshold
#print axioms LocalStar.Rootless.r88C_metric_dyadic_threshold
