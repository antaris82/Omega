import Rootless_Global.G0j19IntrinsicDtNEntries
import LocalStar.TreeStars

open CSR CRing TField TOField ListOps

namespace LocalStar.Rootless

theorem r57_global_dropB_inconsistent
    {b : TreeN} (hb : TreeN.PathLT TreeN.zero b)
    (v : Word (Child b)) (B : Ground.Terminals b)
    (hterm : ∀ w, InL w B.list → InL w (FTree.starTree v).verts)
    (hselection : B.memB = FTree.dropB v) : False := by
  let c : Child b := Child.first hb
  have hne : (c :: c :: v) ≠ v := (word_ne_grandchild v c c).symm
  have hd : FTree.dropB v (c :: c :: v) = true := FTree.dropB_ne hne
  have ht : B.memB (c :: c :: v) = true := by
    rw [hselection]
    exact hd
  have hm : InL (c :: c :: v) B.list := FTree.terminal_mem_list ht
  exact FTree.starTree_no_grandchild v c c (hterm _ hm)

def r57StarLeafTerminals {b : TreeN}
    (hb : TreeN.PathLT TreeN.zero b) (v : Word (Child b)) :
    Ground.Terminals b where
  list := mapL (fun c => c :: v) (Child.enum b)
  nodup := FTree.nodup_children v
  nonempty := ⟨Child.first hb :: v,
    (FTree.inL_children v _).mpr ⟨Child.first hb, rfl⟩⟩

theorem r57_starLeaf_contained {b : TreeN}
    (hb : TreeN.PathLT TreeN.zero b) (v : Word (Child b)) :
    ∀ w, InL w (r57StarLeafTerminals hb v).list →
      InL w (FTree.starTree v).verts := by
  intro w hw
  exact Or.inr hw

theorem r57_starLeaf_local_dropB {b : TreeN}
    (hb : TreeN.PathLT TreeN.zero b) (v : Word (Child b)) :
    ∀ w, InL w (FTree.starTree v).verts →
      (r57StarLeafTerminals hb v).memB w = FTree.dropB v w := by
  intro w hw
  cases hw with
  | inl h =>
      subst w
      have hnot : ¬ InL v (r57StarLeafTerminals hb v).list := by
        intro hm
        obtain ⟨c, hc⟩ := (FTree.inL_children v v).mp hm
        exact word_ne_child v c hc
      have hf : (r57StarLeafTerminals hb v).memB v = false :=
        Ground.Terminals.memB_false hnot
      rw [hf, FTree.dropB_self]
  | inr hw =>
      have ht : (r57StarLeafTerminals hb v).memB w = true :=
        Ground.Terminals.memB_true hw
      have hne : w ≠ v := by
        intro he
        obtain ⟨c, hc⟩ := (FTree.inL_children v w).mp hw
        exact word_ne_child v c (he.symm.trans hc)
      rw [ht, FTree.dropB_ne hne]

theorem r57_starLeaf_freeResp_offdiag {b : TreeN}
    (hb : TreeN.PathLT TreeN.zero b) (v : Word (Child b))
    (i j : Child b) (hij : i ≠ j) :
    FTree.freeResp (r57StarLeafTerminals hb v) (i :: v) (j :: v) =
      -inv (natCast b) := by
  let B := r57StarLeafTerminals hb v
  have hterm : ∀ w, InL w B.list → InL w (FTree.starTree v).verts :=
    r57_starLeaf_contained hb v
  have hB : FTree.BNonempty (FTree.starTree v) B.memB := by
    obtain ⟨w, hw⟩ := B.nonempty
    exact ⟨w, hterm w hw, Ground.Terminals.memB_true hw⟩
  have hlocal : ∀ w, InL w (FTree.starTree v).verts →
      B.memB w = FTree.dropB v w := r57_starLeaf_local_dropB hb v
  have hfree := FTree.dtnMat_eq_freeResp B hterm (i :: v) (j :: v)
  have hcongr := FTree.dtnMat_congr_B (FTree.starTree v) hB hlocal
    (i :: v) (j :: v)
  calc
    FTree.freeResp B (i :: v) (j :: v) =
      FTree.dtnMat (FTree.starTree v) B.memB (i :: v) (j :: v) := hfree.symm
    _ = FTree.dtnMat (FTree.starTree v) (FTree.dropB v) (i :: v) (j :: v) := hcongr
    _ = -inv (natCast b) := FTree.starTree_center_elim v hb hij

def r57StarChart {b : TreeN}
    (hb : TreeN.PathLT TreeN.zero b)
    (v : Word (Child b)) (origin : TreeZ) :
    OmegaFiniteResponseChart b (zeroAxis hb) where
  origin := origin
  terminals := r57StarLeafTerminals hb v

def r57ChartTerminalImages {b : TreeN} {hb : TreeN.PathLT TreeN.zero b}
    (C : OmegaFiniteResponseChart b (zeroAxis hb)) :
    List (OmegaNode TreeN.zero) :=
  mapL (omegaChartVertex C) C.terminals.list

theorem r57_chartTerminalImages_cover
    {b : TreeN} {hb : TreeN.PathLT TreeN.zero b}
    (C : OmegaFiniteResponseChart b (zeroAxis hb)) :
    ∀ w : OmegaNode TreeN.zero,
      InL w (r57ChartTerminalImages C) ↔
        ∃ z, InL z C.terminals.list ∧ omegaChartVertex C z = w := by
  intro w
  constructor
  · intro hw
    obtain ⟨z, hz, he⟩ := inL_mapL_inv hw
    exact ⟨z, hz, he.symm⟩
  · intro ⟨z, hz, he⟩
    rw [← he]
    exact inL_mapL (omegaChartVertex C) hz

theorem r57_star_anchor_mem
    {b : TreeN} (hb : TreeN.PathLT TreeN.zero b)
    (v : Word (Child b)) (origin : TreeZ) :
    InL (omegaChartVertex (r57StarChart hb v origin)
       (Child.first hb :: v))
       (r57ChartTerminalImages (r57StarChart hb v origin)) := by
  apply inL_mapL (omegaChartVertex (r57StarChart hb v origin))
  exact (FTree.inL_children v _).mpr ⟨Child.first hb, rfl⟩

theorem r57_starOmega_intrinsic_entry
    {b : TreeN} (hb : TreeN.PathLT TreeN.zero b)
    (v : Word (Child b)) (origin : TreeZ)
    (i j : Child b) (hij : i ≠ j) :
    OmegaFiniteDtNEntry
      (r57ChartTerminalImages (r57StarChart hb v origin))
      (omegaChartVertex (r57StarChart hb v origin) (i :: v))
      (omegaChartVertex (r57StarChart hb v origin) (j :: v))
      (-inv (natCast b)) := by
  let C := r57StarChart hb v origin
  let vs := r57ChartTerminalImages C
  have hi : InL (i :: v) C.terminals.list :=
    (FTree.inL_children v _).mpr ⟨i, rfl⟩
  have hne : ∃ w, InL w vs :=
    ⟨omegaChartVertex C (Child.first hb :: v), r57_star_anchor_mem hb v origin⟩
  have hcover := r57_chartTerminalImages_cover C
  have hEntry := omegaFiniteDtNEntry_chart_exists vs hne C hcover (i :: v) (j :: v) hi
  have hvalue : omegaChartResponse C (i :: v) (j :: v) = -inv (natCast b) :=
    r57_starLeaf_freeResp_offdiag hb v i j hij
  rw [hvalue] at hEntry
  exact hEntry

end LocalStar.Rootless

#print axioms LocalStar.Rootless.r57_global_dropB_inconsistent
#print axioms LocalStar.Rootless.r57_starLeaf_contained
#print axioms LocalStar.Rootless.r57_starLeaf_local_dropB
#print axioms LocalStar.Rootless.r57_starLeaf_freeResp_offdiag
#print axioms LocalStar.Rootless.r57_chartTerminalImages_cover
#print axioms LocalStar.Rootless.r57_star_anchor_mem
#print axioms LocalStar.Rootless.r57_starOmega_intrinsic_entry
