import Phase3_0188.GenesisDRPRegionalReadBoundary
import Phase3_0188.GenesisDRPSiblingRecord
open CSR CRing TField TOField TreeR LocalStar.PolyId
open LocalStar.SComplex
namespace LocalStar.Rootless

local notation "o" => TreeN.zero
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
local notation "P" => omegaHaarCompletion_reminimize
local notation "R" => omegaHaarCompletion_reflection
local notation "A" => omegaHaarCompletion_add
local notation "D" => omegaHaarCompletion_difference
local notation "S" => omegaHaarCompletion_scale
local notation "Z" => omegaHaarCompletion_zero
local notation "B" => omegaHaarCompletion_pair
local notation "En" => omegaHaarCompletion_energy
local notation "e" => p3daBinaryMode
local notation "c₀" => p3daBinaryChild
local notation "c₁" => cnnaBinaryOne
local notation "q" => fun p => r249Base p o
local notation "l" => fun p => r249Deep p o TreeN.two [c₀,c₀]
local notation "r" => fun p => r249Deep p o TreeN.two [c₀,c₁]
local notation "L" => fun p => r249Profile p o TreeN.two (TreeN.zero_le _) [c₀,c₀]
local notation "U" => fun p => r249Profile p o TreeN.two (TreeN.zero_le _) [c₀,c₁]
local notation "kQ" => (r248CEnergy o TreeN.two)
local notation "k" => (TreeR.ofQ kQ)
local notation "halfQ" => (inv (𝟙+𝟙) : QStar)
local notation "half" => (TreeR.ofQ halfQ)
local notation "m" => omegaRealTwo
local notation "Hx" => omegaHaarCompletion_energy

theorem p1_home (p : N) (a b : F) :
    P p (ffDRPSiblingCut p false) (p3exRunCuts p (ffDRPSiblingCutsThree p) (ffDRPSiblingState p a b)) =
      S p ((𝟙 + -(m*k))*a + -(m*k*k*b)) (e p [c₀]) := ff_drp_sibling_home_amplitude_closed p a b
theorem p2_reverse_blind (p : N) (a b d : F) :
    P p (ffDRPSiblingCut p false) (p3exRunCuts p [l p,q p,r p] (ffDRPSiblingState p a b)) =
      P p (ffDRPSiblingCut p false) (p3exRunCuts p [l p,q p,r p] (ffDRPSiblingState p a d)) :=
    ff_drp_sibling_reverse_blind p a b d
theorem p3_budget (qq z ε : F) (h0 : absR z ≤ ε) (h1 : absR (qq + -z) ≤ ε) : qq ≤ ε+ε :=
    ff_drp_two_value_error_budget qq z ε h0 h1
#print axioms LocalStar.Rootless.p1_home
#print axioms LocalStar.Rootless.p2_reverse_blind
#print axioms LocalStar.Rootless.p3_budget
