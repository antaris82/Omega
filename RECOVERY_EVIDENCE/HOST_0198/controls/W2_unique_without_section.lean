import Phase3_0198.GenesisFoilAutonomy
open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless
-- mutant: uniqueness of the top dynamics without a right inverse
theorem w2 {X Y : Type} (read : X → Y) (step : X → X) (a b : Y → Y)
    (ha : ∀ x, read (step x) = a (read x)) (hb : ∀ x, read (step x) = b (read x)) (y : Y) : a y = b y :=
  ff_foil_autonomy_unique read step (fun _ => by assumption) (by intro y; rfl) a b ha hb y
end LocalStar.Rootless
