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

theorem p1 (p : N) (g : FFLateralSite) (c : Child (r248Arity g.arity))
    (hc : c.idx ≠ g.out.idx) (a b t : F) (j : TreeN) :
    E p (A p (ffFoilRaceCell p g.node g.arity c a b) (S p t (X p g j))) = (a*a+b*b)+t*t :=
    ff_foil_race_cell_fresh_energy p g c hc a b t j
theorem p2 (p : N) (g : FFLateralSite) (x : H p) (n : TreeN) :
    B p (X p g o) (I p (L p g false) (s n) x) = B p (Y p g n) x := ff_foil_lateral_sample_read p g x n
theorem p3 (p : N) (g : FFLateralSite) (x : H p) (n : TreeN) :
    E p (P p (ffPhaseOutput g) x) + ffFoilFreshEnergy p g x n ≤ E p x := ff_foil_fresh_prefix_budget p g x n
#print axioms LocalStar.Rootless.p1
#print axioms LocalStar.Rootless.p2
#print axioms LocalStar.Rootless.p3
#print axioms LocalStar.Rootless.ff_bank_converter_coefficients
