import Phase3_0195.GenesisFoilProjectiveBoundary
import Phase3_0195.GenesisFoilProductBoundary
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "F" => TreeR QStar
-- mutant: margin no-go without positive trace
theorem w2 (r t d l m : F) (hgap : d*t < r)
    (hl : r*l ≤ (d*t)*m) (hm : r*m ≤ (d*t)*l) : False := by
  have hh := TreeR.add_le_add hl hm
  rw [← left_distrib r l m,← left_distrib (d*t) m l,add_comm m l] at hh
  exact TreeR.not_lt_of_le hh hgap
end LocalStar.Rootless
