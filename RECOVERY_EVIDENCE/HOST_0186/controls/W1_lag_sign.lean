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

theorem w1_lag_sign (p : N) (g : FFLateralSite) (f : TreeN) :
    ffDRPLagTwo p g f (ffDRPTrain p g o (ffDRPLagSource false)) = -ffDRPFiveNat drpN352 :=
    by rw [(ff_drp_lag_two_five_exact p g f).1]
#print axioms LocalStar.Rootless.w1_lag_sign
