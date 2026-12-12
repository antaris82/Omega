import Phase3_0189.GenesisFoilSelection
import Phase3_0189.GenesisDRPRateIdentifiability
open CSR CRing TField TOField TreeR LocalStar.PolyId
namespace LocalStar.Rootless
open LocalStar.SComplex
local notation "F" => TreeR QStar

theorem c1_em (Q : Prop) : Q ∨ ¬Q := Classical.em Q
#print axioms LocalStar.Rootless.c1_em
