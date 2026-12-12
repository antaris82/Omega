import Phase3_0194.GenesisFoilOutgoingOrientation
open CSR CRing TField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
-- mutant: no-entry without injectivity
theorem w3 (p : N) (T : H p → H p) (r x : H p) (hr : T r = r) (n : TreeN) :
    cnnaMemory_iter p T n x = r ↔ x = r := by
  induction n with
  | nil => exact Iff.rfl
  | cons k n ih =>
    cases k
    change T (cnnaMemory_iter p T n x) = r ↔ x = r
    constructor
    · intro he
      exact ih.mp he
    · intro he
      rw [ih.mpr he,hr]
end LocalStar.Rootless
