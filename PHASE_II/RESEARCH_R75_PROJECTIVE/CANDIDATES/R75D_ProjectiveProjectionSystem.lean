import ConsolidatedR75.TraceSeparation
import Rootless_Global.G556HaarCompletionProjectionGeometry

open CSR CRing TField TOField ListOps TreeR

namespace LocalStar
namespace Rootless

open Energy

-- The actual partial order on OmegaHaarAnchorIndex, not an assumed total order.
-- These fibers are projected global classes, not arbitrary elements of local G425.
def r75D_projectionFiber (p : OmegaNode TreeN.zero) (a : OmegaHaarAnchorIndex) : Type :=
  {A : OmegaHaarNamedEnergyCompletion p // omegaHaarCompletion_reminimize p a A = A}

-- Restriction along comparable anchors uses the existing global projection.
def r75D_projectionRestrict (p : OmegaNode TreeN.zero)
    (a d : OmegaHaarAnchorIndex) (_h : OmegaHaarAnchorLE a d)
    (x : r75D_projectionFiber p d) : r75D_projectionFiber p a :=
  ⟨omegaHaarCompletion_reminimize p a x.val,
   omegaHaarCompletion_reminimize_idem p a x.val⟩

theorem r75D_projectionRestrict_self (p : OmegaNode TreeN.zero)
    (a : OmegaHaarAnchorIndex) (x : r75D_projectionFiber p a) :
    r75D_projectionRestrict p a a (omegaHaarAnchorLE_refl a) x = x := by
  apply Subtype.ext
  exact x.property

theorem r75D_projectionRestrict_comp (p : OmegaNode TreeN.zero)
    (a d s : OmegaHaarAnchorIndex) (h : OmegaHaarAnchorLE a d)
    (g : OmegaHaarAnchorLE d s) (x : r75D_projectionFiber p s) :
    r75D_projectionRestrict p a d h (r75D_projectionRestrict p d s g x) =
      r75D_projectionRestrict p a s (omegaHaarAnchorLE_trans a d s h g) x := by
  apply Subtype.ext
  exact omegaHaarCompletion_reminimize_nested_down p a d h x.val

-- Global-to-level maps are defined without any representative selection.
def r75D_globalProjection (p : OmegaNode TreeN.zero) (A : OmegaHaarNamedEnergyCompletion p)
    (a : OmegaHaarAnchorIndex) : r75D_projectionFiber p a :=
  ⟨omegaHaarCompletion_reminimize p a A,
   omegaHaarCompletion_reminimize_idem p a A⟩

theorem r75D_globalProjection_compatible (p : OmegaNode TreeN.zero)
    (A : OmegaHaarNamedEnergyCompletion p) (a d : OmegaHaarAnchorIndex)
    (h : OmegaHaarAnchorLE a d) :
    r75D_projectionRestrict p a d h (r75D_globalProjection p A d) =
      r75D_globalProjection p A a := by
  apply Subtype.ext
  exact omegaHaarCompletion_reminimize_nested_down p a d h A

structure R75ProjectionLimit (p : OmegaNode TreeN.zero) where
  components : ∀ a : OmegaHaarAnchorIndex, r75D_projectionFiber p a
  compatible : ∀ (a d : OmegaHaarAnchorIndex) (h : OmegaHaarAnchorLE a d),
    r75D_projectionRestrict p a d h (components d) = components a

def r75D_globalToProjective (p : OmegaNode TreeN.zero)
    (A : OmegaHaarNamedEnergyCompletion p) : R75ProjectionLimit p where
  components := r75D_globalProjection p A
  compatible := r75D_globalProjection_compatible p A

theorem r75D_globalToProjective_injective (p : OmegaNode TreeN.zero) :
    Function.Injective (r75D_globalToProjective p) := by
  intro A B h
  apply r75C_eq_of_all_projections_eq p A B
  intro a
  exact congrArg (fun X : R75ProjectionLimit p => (X.components a).val) h

-- A trace at a larger comparable anchor determines a smaller projected value.
theorem r75D_trace_large_determines_small_projection (p : OmegaNode TreeN.zero)
    (a d : OmegaHaarAnchorIndex) (h : OmegaHaarAnchorLE a d)
    (A B : OmegaHaarNamedEnergyCompletion p)
    (ht : r73HaarLocalTrace p d A = r73HaarLocalTrace p d B) :
    omegaHaarCompletion_reminimize p a A = omegaHaarCompletion_reminimize p a B := by
  have hd := r74_trace_eq_implies_projection_eq p d A B ht
  have hs := congrArg (omegaHaarCompletion_reminimize p a) hd
  rw [omegaHaarCompletion_reminimize_nested_down p a d h A,
      omegaHaarCompletion_reminimize_nested_down p a d h B] at hs
  exact hs

-- Cofinality is explicitly assumed, not inferred from an arbitrary family.
theorem r75D_cofinal_traces_separate (p : OmegaNode TreeN.zero)
    (selected : OmegaHaarAnchorIndex → Prop)
    (cofinal : ∀ a : OmegaHaarAnchorIndex,
      ∃ d : OmegaHaarAnchorIndex, selected d ∧ OmegaHaarAnchorLE a d)
    (A B : OmegaHaarNamedEnergyCompletion p)
    (h : ∀ d : OmegaHaarAnchorIndex, selected d →
      r73HaarLocalTrace p d A = r73HaarLocalTrace p d B) : A = B := by
  apply r75C_eq_of_all_projections_eq p A B
  intro a
  obtain ⟨d, hd, had⟩ := cofinal a
  exact r75D_trace_large_determines_small_projection p a d had A B (h d hd)

#print axioms LocalStar.Rootless.r75D_projectionRestrict_self
#print axioms LocalStar.Rootless.r75D_projectionRestrict_comp
#print axioms LocalStar.Rootless.r75D_globalProjection_compatible
#print axioms LocalStar.Rootless.r75D_globalToProjective_injective
#print axioms LocalStar.Rootless.r75D_trace_large_determines_small_projection
#print axioms LocalStar.Rootless.r75D_cofinal_traces_separate
