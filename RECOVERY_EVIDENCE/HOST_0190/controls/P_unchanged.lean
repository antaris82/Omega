import Phase3_0190.GenesisFoilResidualRace
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless

local notation "o" => TreeN.zero
local notation "s" => TreeN.succ
local notation "N" => OmegaNode o
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "F" => TreeR QStar
local notation "A" => omegaHaarCompletion_add
local notation "S" => omegaHaarCompletion_scale
local notation "B" => omegaHaarCompletion_pair
local notation "P" => omegaHaarCompletion_reminimize
local notation "E" => omegaHaarCompletion_energy
local notation "Z" => omegaHaarCompletion_zero

theorem p1_cell_energy (p v : N) (b : TreeN) (c : Child (r248Arity b)) (a d : F) :
    E p (ffFoilRaceCell p v b c a d) = a*a+d*d := ff_foil_race_cell_energy p v b c a d
theorem p2_cross (w q : F) : (𝟙 + -q)*w + -(q*(𝟙 + -w)) = w + -q := ff_foil_race_cross_identity w q
theorem p3_antipodal (r v : F) (hp : r+v = 𝟘) (hm : r + -v = 𝟘) : r = 𝟘 ∧ v = 𝟘 :=
    ff_foil_affine_antipodal_dark r v hp hm
#print axioms LocalStar.Rootless.p1_cell_energy
#print axioms LocalStar.Rootless.p2_cross
#print axioms LocalStar.Rootless.p3_antipodal
