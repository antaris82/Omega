import Phase3_0197.GenesisFoilLogicalBoundary
import Phase3_0197.GenesisDRPAffineResponse
open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless
-- mutant: exclusivity from the two negative facts, with no decision
theorem w1 (L R : Prop) (h : ¬ (L ∧ R) ∧ ¬ (¬ L ∧ ¬ R)) : FFDRPExactlyOne L R :=
  (ff_foil_logical_exclusive_dense_iff L R).mpr h
end LocalStar.Rootless
