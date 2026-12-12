import Phase3_0192.GenesisFoilExteriorBudget
import Phase3_0158.SharedRecordBankShadow
open CSR CRing TField TOField TreeR ListOps
namespace LocalStar.Rootless
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
local notation "B" => omegaHaarCompletion_pair
local notation "E" => omegaHaarCompletion_energy
local notation "A" => omegaHaarCompletion_add
local notation "S" => omegaHaarCompletion_scale
local notation "P" => omegaHaarCompletion_reminimize
local notation "L" => ffLateralLimit
local notation "I" => cnnaMemory_iter
local notation "Y" => ffLateralIn
local notation "X" => ffLateralOut

theorem w2 (p : N) (g : FFLateralSite) (c : Child (r248Arity g.arity))
    (hc : c.idx ≠ g.out.idx) (a b : F) (n : TreeN) :
    I p (L p g false) n (ffFoilRaceCell p g.node g.arity c a b) =
      ffFoilRaceCell p g.node g.arity c a b :=
    ff_foil_race_cell_frozen p g c hc hc a b n
#print axioms LocalStar.Rootless.w2
