import ChannelStep

open CSR CRing TField TreeR
namespace LocalStar.Rootless
open Energy FTree Ground
set_option maxRecDepth 3500

local notation "oZ" => (fun z : TreeZ => (OmegaNode.spine z : OmegaNode TreeN.zero))
local notation "H" => OmegaHaarNamedEnergyCompletion
local notation "W" => R248Word TreeN.zero
local notation "ip" => omegaHaarCompletion_pair
local notation "ad" => omegaHaarCompletion_add
local notation "sc" => omegaHaarCompletion_scale
local notation "Z" => omegaHaarCompletion_zero
local notation "U" => p3selTransport (-TreeZ.oneZ)

def p3rcSpineWord : Nat → W
  | 0 => []
  | n+1 => p3daBinaryChild :: p3rcSpineWord n

def p3rcMode (z : TreeZ) (n : Nat) : H (oZ z) :=
  p3daBinaryMode (oZ z) (p3rcSpineWord n)

local notation "e" => p3rcMode

theorem p3rc_word_length (n : Nat) : (p3rcSpineWord n).length = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change (p3rcSpineWord n).length + 1 = n+1
    rw [ih]

theorem p3rc_mode_unit (z : TreeZ) (n : Nat) : ip (oZ z) (e z n) (e z n) = 𝟙 :=
  p3da_binary_mode_unit _ _

theorem p3rc_mode_orth (z : TreeZ) (j k : Nat) (hne : j ≠ k) :
    ip (oZ z) (e z j) (e z k) = 𝟘 := by
  apply p3da_binary_mode_orth
  intro h
  have hh := congrArg List.length h
  rw [p3rc_word_length,p3rc_word_length] at hh
  exact hne hh

theorem p3rc_root_shift (z : TreeZ) (j : Nat) :
    omegaTranslate TreeN.zero TreeZ.oneZ
      (omegaSelectedWordNode TreeN.zero (oZ z) (p3rcSpineWord j)) =
      omegaSelectedWordNode TreeN.zero (oZ z) (p3rcSpineWord (j+1)) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [p3rcSpineWord,p3rcSpineWord,omegaSelectedWordNode_cons,omegaSelectedWordNode_cons,
      omegaTranslate_step,ih]

theorem p3rc_mode_shift (z : TreeZ) (j : Nat) : U (oZ z) (e z j) = e z (j+1) := by
  apply p3cs_mode_transport
  rw [neg_neg]
  exact p3rc_root_shift z j

def p3rcCell (z : TreeZ) (j : Nat) (x : H (oZ z)) : H (oZ z) :=
  ad (oZ z) (sc (oZ z) (ip (oZ z) x (e z j)) (e z j))
    (sc (oZ z) (ip (oZ z) x (e z (j+1))) (e z (j+1)))

def p3rcBasePrep (z : TreeZ) (x : H (oZ z)) : H (oZ z) :=
  ad (oZ z) (cnnaBinaryShell (oZ z) [] x)
    (cnnaBinaryShell (oZ z) [p3daBinaryChild] x)

theorem p3rc_actual_preparation (z : TreeZ) (x : H (oZ z)) : p3rcCell z 0 x = p3rcBasePrep z x := by
  unfold p3rcBasePrep
  rw [cnna_binary_shell_rank_one,cnna_binary_shell_rank_one]
  rfl

theorem p3rc_mode_coefficient_covariant (z : TreeZ) (j : Nat) (x : H (oZ z)) :
    ip (oZ z) (U (oZ z) x) (e z (j+1)) = ip (oZ z) x (e z j) := by
  rw [← p3rc_mode_shift,p3sel_transport_pair]

theorem p3rc_cell_covariant (z : TreeZ) (j : Nat) (x : H (oZ z)) :
    p3rcCell z (j+1) (U (oZ z) x) = U (oZ z) (p3rcCell z j x) := by
  unfold p3rcCell
  rw [p3sel_transport_add,p3sel_transport_scale,p3sel_transport_scale,
    p3rc_mode_shift,p3rc_mode_shift,p3rc_mode_coefficient_covariant,p3rc_mode_coefficient_covariant]

theorem p3rc_cell_far_coeff (z : TreeZ) (j k : Nat) (x : H (oZ z))
    (h₁ : j ≠ k) (h₂ : j+1 ≠ k) : ip (oZ z) (p3rcCell z j x) (e z k) = 𝟘 := by
  unfold p3rcCell
  rw [omegaHaarCompletion_pair_add_left,omegaHaarCompletion_pair_scale_left,
    omegaHaarCompletion_pair_scale_left,p3rc_mode_orth z j k h₁,p3rc_mode_orth z (j+1) k h₂,
    mul_zero,mul_zero,add_zero]

theorem p3rc_disjoint_cells (z : TreeZ) (j k : Nat) (x : H (oZ z))
    (hne : j+1 < k) : p3rcCell z j (p3rcCell z k x) = Z (oZ z) := by
  rw [p3rcCell]
  rw [p3rc_cell_far_coeff z k j x (by omega) (by omega),
    p3rc_cell_far_coeff z k (j+1) x (by omega) (by omega),
    omegaHaarCompletion_scale_zero,omegaHaarCompletion_scale_zero,omegaHaarCompletion_add_zero]

theorem p3rc_two_anchors_no_common (z : TreeZ) (j k : Nat) (x : H (oZ z))
    (hne : j+1 < k) (hj : p3rcCell z j x = x) (hk : p3rcCell z k x = x) : x = Z (oZ z) := by
  calc
    x = p3rcCell z j x := hj.symm
    _ = p3rcCell z j (p3rcCell z k x) := congrArg (p3rcCell z j) hk.symm
    _ = Z (oZ z) := p3rc_disjoint_cells z j k x hne

theorem p3rc_adjacent_anchors_shape (z : TreeZ) (j : Nat) (x : H (oZ z))
    (hj : p3rcCell z j x = x) (hk : p3rcCell z (j+1) x = x) :
    x = sc (oZ z) (ip (oZ z) x (e z (j+1))) (e z (j+1)) := by
  have h : ip (oZ z) x (e z j) = 𝟘 := by
    calc
      _ = ip (oZ z) (p3rcCell z (j+1) x) (e z j) := congrArg (fun y => ip (oZ z) y (e z j)) hk.symm
      _ = _ := p3rc_cell_far_coeff z (j+1) j x (by omega) (by omega)
  calc
    x = p3rcCell z j x := hj.symm
    _ = _ := by
      unfold p3rcCell
      rw [h,omegaHaarCompletion_scale_zero,omegaHaarCompletion_zero_add]

theorem p3rc_no_shift_stable_selection (z : TreeZ)
    (h : ∀ x : H (oZ z), p3rcBasePrep z x = x → p3rcBasePrep z (U (oZ z) x) = U (oZ z) x)
    (x : H (oZ z)) (hx : p3rcBasePrep z x = x) : x = Z (oZ z) := by
  let y := U (oZ z) x
  let w := U (oZ z) y
  have h0 : p3rcCell z 0 x = x := (p3rc_actual_preparation z x).trans hx
  have h1 : p3rcCell z 1 y = y :=
    (p3rc_cell_covariant z 0 x).trans (congrArg (U (oZ z)) h0)
  have h2 : p3rcCell z 2 w = w :=
    (p3rc_cell_covariant z 1 y).trans (congrArg (U (oZ z)) h1)
  have hw : w = Z (oZ z) :=
    p3rc_two_anchors_no_common z 0 2 w (by omega)
      ((p3rc_actual_preparation z w).trans (h y (h x hx))) h2
  apply omegaHaarCompletion_pair_ext (oZ z)
  intro v
  have hp := p3sel_transport_pair (-TreeZ.oneZ) (oZ z)
    (U (oZ z) v) y
  change ip (oZ z) (U (oZ z) (U (oZ z) v)) w = ip (oZ z) (U (oZ z) v) (U (oZ z) x) at hp
  rw [hw,omegaHaarCompletion_pair_zero_right,p3sel_transport_pair] at hp
  rw [omegaHaarCompletion_pair_zero_right]
  exact hp.symm


theorem p3rc_two_moves_leave_initial_cell (z : TreeZ) (x : H (oZ z))
    (hx : p3rcBasePrep z x = x) :
    p3rcBasePrep z (U (oZ z) (U (oZ z) x)) = Z (oZ z) := by
  let y := U (oZ z) x
  let w := U (oZ z) y
  have h0 : p3rcCell z 0 x = x := (p3rc_actual_preparation z x).trans hx
  have h1 : p3rcCell z 1 y = y :=
    (p3rc_cell_covariant z 0 x).trans (congrArg (U (oZ z)) h0)
  have h2 : p3rcCell z 2 w = w :=
    (p3rc_cell_covariant z 1 y).trans (congrArg (U (oZ z)) h1)
  change p3rcBasePrep z w = _
  rw [← p3rc_actual_preparation,← h2]
  exact p3rc_disjoint_cells z 0 2 w (by omega)


theorem p3rc_adjacent_overlap_exact (z : TreeZ) (j : Nat) (x : H (oZ z)) :
    (p3rcCell z j x = x ∧ p3rcCell z (j+1) x = x) ↔
      ∃ a : TreeR QStar, x = sc (oZ z) a (e z (j+1)) := by
  constructor
  · intro h
    exact ⟨_,p3rc_adjacent_anchors_shape z j x h.1 h.2⟩
  · rintro ⟨a,rfl⟩
    constructor
    · unfold p3rcCell
      rw [omegaHaarCompletion_pair_scale_left,omegaHaarCompletion_pair_scale_left,
        p3rc_mode_orth z (j+1) j (by omega),p3rc_mode_unit,mul_zero,mul_one,
        omegaHaarCompletion_scale_zero,omegaHaarCompletion_zero_add]
    · unfold p3rcCell
      rw [omegaHaarCompletion_pair_scale_left,omegaHaarCompletion_pair_scale_left,
        p3rc_mode_unit,p3rc_mode_orth z (j+1) ((j+1)+1) (by omega),mul_one,mul_zero,
        omegaHaarCompletion_scale_zero,omegaHaarCompletion_add_zero]

end LocalStar.Rootless


#print axioms LocalStar.Rootless.p3rc_word_length
#print axioms LocalStar.Rootless.p3rc_mode_unit
#print axioms LocalStar.Rootless.p3rc_mode_orth
#print axioms LocalStar.Rootless.p3rc_root_shift
#print axioms LocalStar.Rootless.p3rc_mode_shift
#print axioms LocalStar.Rootless.p3rc_actual_preparation
#print axioms LocalStar.Rootless.p3rc_mode_coefficient_covariant
#print axioms LocalStar.Rootless.p3rc_cell_covariant
#print axioms LocalStar.Rootless.p3rc_cell_far_coeff
#print axioms LocalStar.Rootless.p3rc_disjoint_cells
#print axioms LocalStar.Rootless.p3rc_two_anchors_no_common
#print axioms LocalStar.Rootless.p3rc_adjacent_anchors_shape
#print axioms LocalStar.Rootless.p3rc_no_shift_stable_selection
#print axioms LocalStar.Rootless.p3rc_two_moves_leave_initial_cell
#print axioms LocalStar.Rootless.p3rc_adjacent_overlap_exact
