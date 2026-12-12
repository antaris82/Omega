import Phase3_0186.GenesisDRPFixedLag
import Phase3_0185.GenesisDRPIntrinsicLists
import Phase3_0185.GenesisDRPMatchedLoading
open CSR CRing TField TOField TreeR ListOps
namespace LocalStar.Rootless

local notation "drpN12" => (TreeN.two * (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ TreeN.two)))))
local notation "drpN16" => (TreeN.two * (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ TreeN.two)))))))
local notation "drpN20" => (TreeN.two * (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ TreeN.two)))))))))
local notation "drpN21" => (TreeN.two * (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ TreeN.two)))))))) + TreeN.one)
local notation "drpN252" => (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ TreeN.two))))) + TreeN.one) + TreeN.one) + TreeN.one)))
local notation "drpN320" => (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ TreeN.two)))))))))))))
local notation "drpN352" => (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.succ (TreeN.succ (TreeN.succ TreeN.two))) + TreeN.one))))))
local notation "drpN420" => (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ TreeN.two)))) + TreeN.one))) + TreeN.one)))
local notation "drpN672" => (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.two * (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ (TreeN.succ TreeN.two)))))))) + TreeN.one))))))
open Energy

local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "i1" => s o
local notation "i2" => s i1
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "R" => TreeR QStar
local notation "A" => omegaHaarCompletion_add
local notation "B" => omegaHaarCompletion_pair
local notation "P" => omegaHaarCompletion_reminimize
local notation "Z" => omegaHaarCompletion_zero
local notation "S" => omegaHaarCompletion_scale
local notation "X" => ffLateralOut
local notation "Y" => ffLateralIn

theorem p1_lag (p : N) (g : FFLateralSite) (f : TreeN) :
    ffDRPLagTwo p g f (ffDRPTrain p g o (ffDRPLagSource false)) = ffDRPFiveNat drpN352 :=
    (ff_drp_lag_two_five_exact p g f).1
theorem p2_count {α : Type} (a : α) (n : TreeN) : LocalStar.countL (ffDRPRepeat a n) = n :=
    ff_drp_repeat_count a n
theorem p3_inlet (p : N) (g : FFLateralSite) (f : TreeN) (hf : TreeN.PathLE g.arity f) (b : R) (n : TreeN) :
    ffDRPRun p g f (TreeN.succ n)
        (ffDRPTrain p g TreeN.zero (ffDRPLoadMouth g f b n :: ffDRPLoadTrain g f b n)) =
    ffDRPState p g f 𝟘 (b*(𝟙 + -(ffDRPLoadPower (ffRecordSelfAmplitude g f) n*ffDRPLoadPower (ffRecordSelfAmplitude g f) n))) []
        (ffDRPLoadBank g f n (-(b*ffDRPLoadPower (ffRecordSelfAmplitude g f) n)) []) :=
    ff_drp_load_inlet_realization p g f hf b n
#print axioms LocalStar.Rootless.p1_lag
#print axioms LocalStar.Rootless.p2_count
#print axioms LocalStar.Rootless.p3_inlet
