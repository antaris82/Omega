import Phase3_0194.GenesisFoilOutgoingOrientation
open CSR CRing TField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
-- mutant: contrast with c^2 + d^2
private def fpL : PE := PE.var o
private def fpR : PE := PE.var (s o)
private def fpC : PE := PE.var (s (s o))
private def fpD : PE := PE.var (s (s (s o)))
theorem w4 : polyCheck
    (((fpC*fpC)*fpL)*fpR + -(((fpD*fpD)*fpR)*fpL))
    (((fpC*fpC)+ (fpD*fpD))*(fpL*fpR)) = true := by decide +kernel
end LocalStar.Rootless
