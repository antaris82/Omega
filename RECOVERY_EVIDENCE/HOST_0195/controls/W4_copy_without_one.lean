import Phase3_0195.GenesisFoilProjectiveBoundary
import Phase3_0195.GenesisFoilProductBoundary
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "F" => TreeR QStar
-- mutant: copy obstruction without excluding 1
theorem w4 (z : F) (hn : z ≠ 𝟘) : z*z ≠ z :=
  ff_foil_copy_pair_obstruction z hn (by assumption)
end LocalStar.Rootless
