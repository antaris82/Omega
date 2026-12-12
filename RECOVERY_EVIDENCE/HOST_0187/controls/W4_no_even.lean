import Phase3_0187.GenesisDRPBeforeRead
open CSR CRing TField TOField TreeR ListOps
namespace LocalStar.Rootless
open Energy
local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "i1" => s o
local notation "i2" => s i1
local notation "i3" => s i2
local notation "i4" => s i3
local notation "i5" => s i4
local notation "i6" => s i5
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "R" => TreeR QStar
local notation "P" => omegaHaarCompletion_reminimize
local notation "A" => omegaHaarCompletion_add
local notation "D" => omegaHaarCompletion_difference
local notation "B" => omegaHaarCompletion_pair
local notation "S" => omegaHaarCompletion_scale
local notation "Z" => omegaHaarCompletion_zero
local notation "En" => omegaHaarCompletion_energy
local notation "X" => ffLateralOut
local notation "G" => ffDRPBank
local notation "C" => ffDRPState
local notation "J" => ffRecordAperture
local notation "emit" => ffDRPEmit
local notation "next" => ffDRPNext


theorem w4_no_even (p : N) (g : FFLateralSite) (f : TreeN)
    (hf : TreeN.PathLE g.arity f) (lane : Bool) {α : Type} (q : H p → α) :
    q (ffDRPBoxRead p g lane (ffDRPBoxFront p g f false)) =
      q (ffDRPBoxRead p g lane (ffDRPBoxFront p g f true)) :=
    ff_drp_box_single_even_blind p g f hf lane q (fun _ => rfl)
#print axioms LocalStar.Rootless.w4_no_even
