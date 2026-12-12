import Phase3_0194.GenesisFoilOutgoingOrientation
open CSR CRing TField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
-- mutant: selected mode lands in slot 2 instead of slot 1
theorem w1 (p : N) (g : FFLateralSite) (c : Child (r248Arity g.arity))
    (hc : c.idx ≠ g.out.idx) : ffFoilDrainRound p g c (ffFoilDrainMode p g c) = ffLateralOut p g (s (s o)) := by
  rw [ff_foil_drain_selected p g c hc]
end LocalStar.Rootless
