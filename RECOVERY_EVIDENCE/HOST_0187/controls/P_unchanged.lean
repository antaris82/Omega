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


theorem p1_power_succ (x : R) (n : TreeN) :
    ffDRPLoadPower x (TreeN.succ n) = ffDRPLoadPower x n * x := ff_drp_load_power_succ x n
theorem p2_gate (p : N) (g : FFLateralSite) (h : g.arity = o)
    (f : TreeN) (hf : TreeN.PathLE g.arity f) :
    En p (P p (ffDRPRegisterCut g false) (ffDRPWriteRegisters p g (ffDRPBoxFront p g f true))) = 𝟘 :=
    (ff_drp_box_common_gate_reads p g h f hf).2.1
theorem p3_complete (p : N) (g : FFLateralSite) (h : g.arity = o)
    (f : TreeN) (hf : TreeN.PathLE g.arity f) (a b : R) (n : TreeN) :
    let x := ffDRPSourceOnly p g f a b
    let y := ffDRPProtectedRounds p g f x ((TreeN.succ (TreeN.succ TreeN.two))+n)
    En p (P p (ffDRPRegisterCut g false) y) + En p (P p (ffDRPRegisterCut g true) y) = En p x :=
    ff_drp_source_effect_complete p g h f hf a b n
#print axioms LocalStar.Rootless.p1_power_succ
#print axioms LocalStar.Rootless.p2_gate
#print axioms LocalStar.Rootless.p3_complete
