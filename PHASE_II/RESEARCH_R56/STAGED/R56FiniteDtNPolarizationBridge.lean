import Rootless_Global.G0j19IntrinsicDtNEntries
import Rootless_Global.G173ExecutableFiniteDtN
import Rootless_Global.G175AnchorFreeDtNAndDualEmbedding
import Rootless_Global.G193TerminalImpulseCompleteness
import Rootless_Global.G70FiniteOrthogonality
import Rootless_Global.G53PrimitiveFiniteHullVariationalEquivalence
import LocalStar.TreeStars

open CSR CRing TField TOField ListOps

namespace LocalStar.Rootless

theorem r56_freeCross_eq_independentFlux
    (anchor : OmegaNode TreeN.zero)
    (vs : List (OmegaNode TreeN.zero)) (ha : InL anchor vs)
    (g h : OmegaNode TreeN.zero → QStar) (B : QStar)
    (hB : OmegaFiniteFreeCrossEnergy vs g h B) :
    B = omegaIndependentBoundaryCurrentValue anchor vs ha g h := by
  obtain ⟨U, E, hU⟩ := omegaFiniteFreeResponse_exists_independent anchor vs ha g
  obtain ⟨V, F, hV⟩ := omegaFiniteFreeResponse_exists_independent anchor vs ha h
  obtain ⟨G, hUV⟩ := omegaFiniteFreeResponse_add vs ⟨anchor,ha⟩ g h U V E F hU hV
  let H := omegaComputedTerminalHullEdges anchor vs
  have hE : omegaEnergyOn TreeN.zero U H = E :=
    omegaFreeResponse_computedHull_saturates anchor vs g U E hU
  have hF : omegaEnergyOn TreeN.zero V H = F :=
    omegaFreeResponse_computedHull_saturates anchor vs h V F hV
  have hG : omegaEnergyOn TreeN.zero (fun v => U v + V v) H = G :=
    omegaFreeResponse_computedHull_saturates anchor vs
      (fun v => g v + h v) (fun v => U v + V v) G hUV
  have hExpand := omegaEnergyOn_add_scaled TreeN.zero H U V (𝟙 : QStar)
  have hUnit : (fun v => U v + (𝟙 : QStar) * V v) = (fun v => U v + V v) := by
    funext v
    rw [one_mul]
  rw [hUnit, hG, hE, hF] at hExpand
  simp only [one_mul] at hExpand
  obtain ⟨E', F', G', hE', hF', hG', hPolar⟩ := hB
  have hE' : E' = E := omegaFiniteFreeEnergy_unique vs g E' E hE' ⟨U,hU⟩
  have hF' : F' = F := omegaFiniteFreeEnergy_unique vs h F' F hF' ⟨V,hV⟩
  have hG' : G' = G := omegaFiniteFreeEnergy_unique vs (fun v => g v + h v)
    G' G hG' ⟨_,hUV⟩
  rw [hE',hF',hG'] at hPolar
  have hCross : B = omegaFiniteCrossEnergy TreeN.zero H U V :=
    omegaFiniteFreeCrossEnergy_cancel E F G B
      (omegaFiniteCrossEnergy TreeN.zero H U V) hPolar hExpand
  have hFlux : OmegaIndependentBoundaryFlux anchor vs g h
      (omegaFiniteCrossEnergy TreeN.zero H U V) := by
    refine ⟨U, E, V, hU, ?_, rfl⟩
    intro v hv
    exact hV.1 v hv
  have hValue := omegaIndependentBoundaryCurrentValue_unique anchor vs ha g h
    (omegaFiniteCrossEnergy TreeN.zero H U V) hFlux
  exact hCross.trans hValue.symm

theorem r56_matrix_spec_intrinsic_entry
    (anchor : OmegaNode TreeN.zero)
    (vs : List (OmegaNode TreeN.zero)) (ha : InL anchor vs)
    (x y : OmegaNode TreeN.zero) :
    OmegaFiniteDtNEntry vs x y (omegaFiniteDtNMatrix anchor vs ha x y) := by
  obtain ⟨B,hB⟩ := omegaFiniteDtNEntry_exists vs ⟨anchor,ha⟩ x y
  have hx : omegaTerminalPoint x = omegaTerminalImpulse x := by
    funext v
    exact (omegaTerminalImpulse_eq_pt x v).symm
  have hy : omegaTerminalPoint y = omegaTerminalImpulse y := by
    funext v
    exact (omegaTerminalImpulse_eq_pt y v).symm
  have hVal := r56_freeCross_eq_independentFlux anchor vs ha
    (omegaTerminalPoint x) (omegaTerminalPoint y) B hB
  rw [hx,hy] at hVal
  change B = omegaFiniteDtNMatrix anchor vs ha x y at hVal
  rw [← hVal]
  exact hB

theorem r56_actual_matrix_eq_chart_freeResp
    {b : TreeN} {hb : TreeN.PathLT TreeN.zero b}
    (anchor : OmegaNode TreeN.zero)
    (vs : List (OmegaNode TreeN.zero)) (ha : InL anchor vs)
    (C : OmegaFiniteResponseChart b (zeroAxis hb))
    (hcover : ∀ v : OmegaNode TreeN.zero,
      InL v vs ↔ ∃ w, InL w C.terminals.list ∧ omegaChartVertex C w = v)
    (x y : Word (Child b)) (hx : InL x C.terminals.list) :
    omegaFiniteDtNMatrix anchor vs ha
      (omegaChartVertex C x) (omegaChartVertex C y) =
    omegaChartResponse C x y := by
  exact omegaFiniteDtNEntry_chart vs ⟨anchor,ha⟩ C hcover x y hx _
    (r56_matrix_spec_intrinsic_entry anchor vs ha _ _)

theorem r56_actual_matrix_anchor_change
    (a b : OmegaNode TreeN.zero) (vs : List (OmegaNode TreeN.zero))
    (ha : InL a vs) (hb : InL b vs) (x y : OmegaNode TreeN.zero) :
    omegaFiniteDtNMatrix a vs ha x y = omegaFiniteDtNMatrix b vs hb x y :=
  omegaFiniteDtNMatrix_anchor_independent a b vs ha hb x y

end LocalStar.Rootless

#print axioms LocalStar.Rootless.r56_freeCross_eq_independentFlux
#print axioms LocalStar.Rootless.r56_matrix_spec_intrinsic_entry
#print axioms LocalStar.Rootless.r56_actual_matrix_eq_chart_freeResp
#print axioms LocalStar.Rootless.r56_actual_matrix_anchor_change

namespace LocalStar.Rootless

theorem r56_actualOmegaStar_offdiag
    {b : TreeN} {hb : TreeN.PathLT TreeN.zero b}
    (v : Word (Child b))
    (anchor : OmegaNode TreeN.zero)
    (vs : List (OmegaNode TreeN.zero)) (ha : InL anchor vs)
    (C : OmegaFiniteResponseChart b (zeroAxis hb))
    (hcover : ∀ x : OmegaNode TreeN.zero,
      InL x vs ↔ ∃ w, InL w C.terminals.list ∧ omegaChartVertex C w = x)
    (hterm : ∀ w, InL w C.terminals.list → InL w (FTree.starTree v).verts)
    (hselection : ∀ w, InL w (FTree.starTree v).verts →
      C.terminals.memB w = FTree.dropB v w)
    (i j : Child b) (hi : InL (i :: v) C.terminals.list)
    (hij : i ≠ j) :
    omegaFiniteDtNMatrix anchor vs ha
      (omegaChartVertex C (i :: v)) (omegaChartVertex C (j :: v)) =
      -inv (natCast b) := by
  have hChart := r56_actual_matrix_eq_chart_freeResp anchor vs ha C hcover
    (i :: v) (j :: v) hi
  have hFTree := FTree.dtnMat_eq_freeResp C.terminals hterm (i :: v) (j :: v)
  have hBne : FTree.BNonempty (FTree.starTree v) C.terminals.memB :=
    ⟨i :: v, hterm _ hi, memB_true hi⟩
  calc
    omegaFiniteDtNMatrix anchor vs ha
      (omegaChartVertex C (i :: v)) (omegaChartVertex C (j :: v)) =
        omegaChartResponse C (i :: v) (j :: v) := hChart
    _ = FTree.dtnMat (FTree.starTree v) C.terminals.memB (i :: v) (j :: v) :=
      hFTree.symm
    _ = FTree.dtnMat (FTree.starTree v) (FTree.dropB v) (i :: v) (j :: v) :=
      FTree.dtnMat_congr_B _ hBne hselection _ _
    _ = -inv (natCast b) := FTree.starTree_center_elim v hb hij

end LocalStar.Rootless

#print axioms LocalStar.Rootless.r56_actualOmegaStar_offdiag
