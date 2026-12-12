import Phase3_0197.GenesisFoilLogicalBoundary
import Phase3_0197.GenesisDRPAffineResponse
open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless
-- mutant: top-level non-exclusivity without transport of R
theorem w3 (L R Ltop Rtop : Prop) (hl : L) (hr : R) (hL : L → Ltop) :
    ¬ FFDRPExactlyOne Ltop Rtop :=
  ff_foil_logical_preserved_both_no_exclusive L R Ltop Rtop hl hr hL (by assumption)
end LocalStar.Rootless
