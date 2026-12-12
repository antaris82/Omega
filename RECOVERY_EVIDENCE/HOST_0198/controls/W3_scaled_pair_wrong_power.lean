import Phase3_0198.GenesisFoilAutonomy
open CSR CRing TField TOField TreeR
namespace LocalStar.Rootless
-- mutant: scaled commutator energy with r instead of r*r
local notation "N" => OmegaNode TreeN.zero
local notation "H" => OmegaHaarNamedEnergyCompletion
theorem w3 (o : N) (a d : OmegaHaarAnchorIndex) (l r : QStar) (x : H o)
    (h : OmegaHaarAngleMode o a d (TreeR.ofQ l) x) :
    omegaHaarCompletion_pair o (omegaHaarCompletion_scale o (TreeR.ofQ r) (omegaHaarCompletion_commutator o a d x))
      (omegaHaarCompletion_scale o (TreeR.ofQ r) (omegaHaarCompletion_commutator o a d x)) =
      TreeR.ofQ (r*ffAngleEnergyQ l) * omegaHaarCompletion_pair o x x :=
  ff_foil_residual_scaled_pair o a d l r x h
end LocalStar.Rootless
