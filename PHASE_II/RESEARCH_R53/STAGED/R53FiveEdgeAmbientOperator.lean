import Rootless_Global.G593HaarFiniteEdgeProjection
import ConsolidatedR51.SignedFiveCycle

open CSR CRing TField TOField TreeR ListOps FinSum

namespace LocalStar.Rootless.R53

abbrev FiveReal := TreeR QStar × TreeR QStar × TreeR QStar × TreeR QStar × TreeR QStar

/-- An orthogonal signed five-cycle on five REAL coefficients. Its
underlying matrix is the same rational one as R51.signedCycle. -/
def signedCycleReal (x : FiveReal) : FiveReal :=
  (-x.2.2.2.2, -x.1, x.2.1, x.2.2.1, x.2.2.2.1)

/-- A marking by five ordered primitive edges; the nonduplication proof is
separate and explicitly required by all claimed orthogonality results. -/
structure FiveEdgeMark where
  e0 : OmegaOrientedEdge TreeN.zero
  e1 : OmegaOrientedEdge TreeN.zero
  e2 : OmegaOrientedEdge TreeN.zero
  e3 : OmegaOrientedEdge TreeN.zero
  e4 : OmegaOrientedEdge TreeN.zero
  nodup : NodupL [e0,e1,e2,e3,e4]

def selectedEdges (M : FiveEdgeMark) : List (OmegaOrientedEdge TreeN.zero) :=
  [M.e0,M.e1,M.e2,M.e3,M.e4]

def readFive (p : OmegaNode TreeN.zero) (M : FiveEdgeMark)
    (U : OmegaHaarNamedEnergyCompletion p) : FiveReal :=
  (r164EdgeCoord p U M.e0, r164EdgeCoord p U M.e1,
   r164EdgeCoord p U M.e2, r164EdgeCoord p U M.e3, r164EdgeCoord p U M.e4)

def writeFive (p : OmegaNode TreeN.zero) (M : FiveEdgeMark)
    (x : FiveReal) : OmegaHaarNamedEnergyCompletion p :=
  omegaHaarCompletion_add p
    (omegaHaarCompletion_scale p x.1 (r163EdgeUnit p M.e0))
    (omegaHaarCompletion_add p
      (omegaHaarCompletion_scale p x.2.1 (r163EdgeUnit p M.e1))
      (omegaHaarCompletion_add p
        (omegaHaarCompletion_scale p x.2.2.1 (r163EdgeUnit p M.e2))
        (omegaHaarCompletion_add p
          (omegaHaarCompletion_scale p x.2.2.2.1 (r163EdgeUnit p M.e3))
          (omegaHaarCompletion_scale p x.2.2.2.2 (r163EdgeUnit p M.e4)))))

/-- An ACTUAL endomorphism on H_p. No extra existence or completion assumption
is used to define it. Dependence on the five-edge marking is explicit. -/
def ambientSignedCycle (p : OmegaNode TreeN.zero) (M : FiveEdgeMark)
    (U : OmegaHaarNamedEnergyCompletion p) : OmegaHaarNamedEnergyCompletion p :=
  omegaHaarCompletion_add p
    (omegaHaarCompletion_difference p U (r164EdgeProjection p (selectedEdges M) U))
    (writeFive p M (signedCycleReal (readFive p M U)))

/-- A marked isometric chart is the exact four-to-five Gram embedding,
now interpreted on five primitive orthonormal edge units of H_p. -/
def markedShellChart (p : OmegaNode TreeN.zero) (M : FiveEdgeMark)
    (a : Child four → QStar) : OmegaHaarNamedEnergyCompletion p :=
  writeFive p M
    (TreeR.ofQ (sumC four a), TreeR.ofQ (a q1),
     TreeR.ofQ (a q2), TreeR.ofQ (a q3), TreeR.ofQ (a q4))

end LocalStar.Rootless.R53
