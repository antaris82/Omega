import Phase3_0194.GenesisFoilOutgoingOrientation
open CSR CRing TField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
-- mutant: outgoing energy b*b instead of a*a
theorem w2 (p : N) (g : FFLateralSite) (c d : Child (r248Arity g.arity))
    (hco : c.idx ≠ g.out.idx) (hcd : c.idx ≠ d.idx) (hdo : d.idx ≠ g.out.idx)
    (hdi : d.idx ≠ g.inlet.idx) (a b : F) (n : TreeN) :
    omegaHaarCompletion_energy p (omegaHaarCompletion_reminimize p (ffPhaseOutput g) (cnnaMemory_iter p (ffFoilDrainRound p g c) (s n) (ffFoilDrainInput p g c d a b))) = b*b := by
  rw [ff_foil_drain_outgoing_energy p g c d hco hcd hdo hdi a b n]
end LocalStar.Rootless
