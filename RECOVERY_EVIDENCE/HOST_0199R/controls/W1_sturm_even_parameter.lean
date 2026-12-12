import Phase3_0199.GenesisFoilAdjacentTransport
import Phase3_0199.GenesisFoilExactComparison
import Phase3_0199.GenesisFoilFutureQuotient
open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless
-- mutant: oddness claimed with an even first parameter
theorem w1 (a c : TreeZ) (n : TreeN) :
    ∃ j : TreeZ, (ffFoilSturmPair (a+a) (c+c) n).2 = j+j+𝟙 :=
  (ff_foil_sturm_pair_odd a c n).2
end LocalStar.Rootless
