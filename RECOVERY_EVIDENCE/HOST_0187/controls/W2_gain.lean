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


theorem w2_gain (p : N) (g : FFLateralSite) (h : g.arity = o)
    (f : TreeN) (hf : TreeN.PathLE g.arity f) (a b : R) (n : TreeN) :
    En p (P p (ffDRPRegisterCut g false) (ffDRPProtectedRounds p g f (ffDRPSourceOnly p g f a b) ((TreeN.succ (TreeN.succ TreeN.two))+n))) =
      (ffRecordSelfAmplitude g f * ffRecordSelfAmplitude g f * omegaRealTwo)*(a*a) := by
    rw [(ff_drp_source_calibrated_register_energy p g h f hf a b n).1]
#print axioms LocalStar.Rootless.w2_gain
