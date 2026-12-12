import ConsolidatedR73.HilbertBridges

open CSR CRing TField TOField ListOps TreeR

namespace LocalStar
namespace Rootless

open Energy

-- R74: exact finite-stage fibers; not a global isometry or a full Hilbert completeness theorem.
theorem r74_trace_eq_iff_stage_eq (p : OmegaNode TreeN.zero) (a : OmegaHaarAnchorIndex)
    (A B : OmegaHaarNamedEnergyCompletion p) :
    r73HaarLocalTrace p a A = r73HaarLocalTrace p a B ↔
      omegaHaarCompletion_sectorStage p a A = omegaHaarCompletion_sectorStage p a B := by
  constructor
  · intro h
    apply Subtype.ext
    apply omegaHaarFormEmbed_injective
      (natCast_pos (TreeN.zero_lt_succ (TreeN.succ a.b)))
      (le_of_lt (omegaHaarBranching_sub_one_pos a.b))
    change omegaHaarFormEmbed
      (natCast_pos (TreeN.zero_lt_succ (TreeN.succ a.b)))
      (le_of_lt (omegaHaarBranching_sub_one_pos a.b))
      (omegaHaarCompletion_sectorStage p a A).val =
      omegaHaarFormEmbed
      (natCast_pos (TreeN.zero_lt_succ (TreeN.succ a.b)))
      (le_of_lt (omegaHaarBranching_sub_one_pos a.b))
      (omegaHaarCompletion_sectorStage p a B).val at h
    exact h
  · intro h
    unfold r73HaarLocalTrace
    rw [h]

theorem r74_trace_eq_implies_projection_eq (p : OmegaNode TreeN.zero) (a : OmegaHaarAnchorIndex)
    (A B : OmegaHaarNamedEnergyCompletion p)
    (h : r73HaarLocalTrace p a A = r73HaarLocalTrace p a B) :
    omegaHaarCompletion_reminimize p a A = omegaHaarCompletion_reminimize p a B := by
  have hs := (r74_trace_eq_iff_stage_eq p a A B).mp h
  unfold omegaHaarCompletion_reminimize
  rw [hs]

theorem r74_trace_injective_on_projection_fixed (p : OmegaNode TreeN.zero) (a : OmegaHaarAnchorIndex)
    (A B : OmegaHaarNamedEnergyCompletion p)
    (hA : omegaHaarCompletion_reminimize p a A = A)
    (hB : omegaHaarCompletion_reminimize p a B = B)
    (ht : r73HaarLocalTrace p a A = r73HaarLocalTrace p a B) : A = B := by
  have he := r74_trace_eq_implies_projection_eq p a A B ht
  exact hA.symm.trans (he.trans hB)

theorem r74_all_traces_eq_iff_all_stages_eq (p : OmegaNode TreeN.zero)
    (A B : OmegaHaarNamedEnergyCompletion p) :
    (∀ a : OmegaHaarAnchorIndex, r73HaarLocalTrace p a A = r73HaarLocalTrace p a B) ↔
      (∀ a : OmegaHaarAnchorIndex,
        omegaHaarCompletion_sectorStage p a A = omegaHaarCompletion_sectorStage p a B) := by
  constructor
  · intro h a
    exact (r74_trace_eq_iff_stage_eq p a A B).mp (h a)
  · intro h a
    exact (r74_trace_eq_iff_stage_eq p a A B).mpr (h a)

theorem r74_all_traces_eq_implies_all_projections_eq (p : OmegaNode TreeN.zero)
    (A B : OmegaHaarNamedEnergyCompletion p)
    (h : ∀ a : OmegaHaarAnchorIndex, r73HaarLocalTrace p a A = r73HaarLocalTrace p a B) :
    ∀ a : OmegaHaarAnchorIndex,
      omegaHaarCompletion_reminimize p a A = omegaHaarCompletion_reminimize p a B := by
  intro a
  exact r74_trace_eq_implies_projection_eq p a A B (h a)

end Rootless
end LocalStar

#print axioms LocalStar.Rootless.r74_trace_eq_iff_stage_eq
#print axioms LocalStar.Rootless.r74_trace_eq_implies_projection_eq
#print axioms LocalStar.Rootless.r74_trace_injective_on_projection_fixed
#print axioms LocalStar.Rootless.r74_all_traces_eq_iff_all_stages_eq
#print axioms LocalStar.Rootless.r74_all_traces_eq_implies_all_projections_eq
