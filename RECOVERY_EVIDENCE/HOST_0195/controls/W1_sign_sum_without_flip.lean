import Phase3_0195.GenesisFoilProjectiveBoundary
import Phase3_0195.GenesisFoilProductBoundary
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "F" => TreeR QStar
-- mutant: cross terms do not cancel without the sign flip
private def g₀ : PE := PE.var o
private def g₁ : PE := PE.var (s o)
private def g₂ : PE := PE.var (s (s o))
private def g₃ : PE := PE.var (s (s (s o)))
private def g₄ : PE := PE.var (s (s (s (s o))))
theorem w1 : polyCheck
    ((g₀*(g₃*g₃)+g₁*(g₃*g₄)+g₂*(g₄*g₄)) + (g₀*(g₃*g₃)+g₁*(g₃*g₄)+g₂*(g₄*g₄)))
    ((g₀+g₀)*(g₃*g₃)+(g₂+g₂)*(g₄*g₄)) = true := by decide +kernel
end LocalStar.Rootless
