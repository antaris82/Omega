import Phase3_0198.GenesisFoilAutonomy
open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless
-- mutant: fibre condition without the intertwining hypothesis
theorem w1 {X Y : Type} (read : X → Y) (step : X → X) (x y : X)
    (he : read x = read y) : read (step x) = read (step y) :=
  ff_foil_autonomy_fibre read step id (by intro z; rfl) x y he
end LocalStar.Rootless
