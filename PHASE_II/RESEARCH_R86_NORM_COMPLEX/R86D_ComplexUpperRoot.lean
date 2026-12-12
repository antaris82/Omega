import ConsolidatedR85.HaarEnergyNorm
import Rootless_Global.G637HaarRotationCoordinates
import Rootless_Global.G598HaarHalfAnglePlane

open CSR CRing TField TOField ListOps TreeR
namespace LocalStar
namespace Rootless

/-- Bereits vorhandene komplexe Paaralgebra r173RotationCoord, kein neuer Zahlträger. -/
def r86D_complexModulus (z : r173RotationCoord) : TreeR QStar :=
  r84C_sqrtR (r173RotationNorm z)

theorem r86D_complexModulus_nonneg (z : r173RotationCoord) :
    (𝟘 : TreeR QStar) ≤ r86D_complexModulus z :=
  r84C_sqrtR_nonneg _

theorem r86D_complexModulus_square (z : r173RotationCoord) :
    r86D_complexModulus z * r86D_complexModulus z = r173RotationNorm z := by
  apply r84C_sqrtR_square
  unfold r173RotationNorm
  exact TreeR.add_le_add (omegaReal_square_nonneg z.1) (omegaReal_square_nonneg z.2)

/-- Vorzeichenfreie obere Zweigformel. Ihre volle Quadrataussage ist noch Beweispflicht. -/
def r86D_upperCandidate (z : r173RotationCoord) : r173RotationCoord :=
  let h : TreeR QStar := TreeR.ofQ (eps (K := QStar) TreeN.one)
  let m := r86D_complexModulus z
  (r84C_sqrtR ((m + z.1) * h), r84C_sqrtR ((m + -z.1) * h))

theorem r86D_upperCandidate_re_nonneg (z : r173RotationCoord) :
    (𝟘 : TreeR QStar) ≤ (r86D_upperCandidate z).1 :=
  r84C_sqrtR_nonneg _

theorem r86D_upperCandidate_im_nonneg (z : r173RotationCoord) :
    (𝟘 : TreeR QStar) ≤ (r86D_upperCandidate z).2 :=
  r84C_sqrtR_nonneg _

end Rootless
end LocalStar
