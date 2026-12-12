import Phase3_0199.GenesisFoilAdjacentTransport
import Phase3_0199.GenesisFoilExactComparison
import Phase3_0199.GenesisFoilFutureQuotient
open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless
-- mutant: future refinement without the observation factorization
theorem w2 {X Y Z : Type} (read : X → Y) (step : X → X) (encode : X → Z) (top : Z → Z) (observe : Z → Y)
    (hstep : ∀ x, encode (step x) = top (encode x)) (x y : X) (h : encode x = encode y) :
    ffFoilHistory read step x = ffFoilHistory read step y :=
  ff_foil_future_refinement read step encode top observe hstep (by assumption) x y h
end LocalStar.Rootless
