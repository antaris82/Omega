# CNNA independent review: exact forgetting at fixed Ω outlet apertures

## Scope

The carrier is the native named Ω Response energy completion. The step is the existing mixed-arity `ffRecordMixedStep`, not a new switched update, reset, or Markov approximation. The readout is the existing nested cut difference `ffRecordAperture`. The finite parameter refers to the longitudinal depth of the aperture, not the dimension of the entire cut or a choice of a physical arity for Ω.

## Kernel statements

Let (U) be the actual step, (X_j) the native outlet modes, (c) the reserve multiplier, and (W_{k+1}) the aperture retaining outlet ages 0 through (k). An unfed state has a coefficient (t) in the transverse mode, nothing on the mouth or pending inlet, and a finite signed bank with youngest packet at age 1.

- `ff_drp_window_coast_split`: after (k) rounds, the initial bank has shifted by (k); the only other contribution is the evolved reserve.
- `ff_drp_window_mature_after`, `ff_drp_window_mature_energy`: at round (k+n), the actual whole projected vector is (tc^n v_k), where (v_k=W_{k+1}U^k Z_\perp). Its quadratic weight has exact multiplier (c^{2n}) relative to round (k).
- `ff_drp_window_forgets_prior_bank`: two unfed states with identical reserve but different initial bank give exactly the same entire projected vector after (k) rounds and at every later round. In particular any function of that vector, not just quadratic energy, agrees. Any fixed finite family of these apertures forgets by the largest of its washout horizons.
- `ff_drp_window_generated_histories`, `ff_drp_window_generated_forgetting`, `ff_drp_window_generated_moving_record`: the same autonomous step generates this kind of pair from pure inlet preparations with no preloaded reserve or outlet. After four rounds the two states have a common reserve but zero versus a signed marked packet. The marked contrast is still exactly readable with the age-following one-mode probe at every later round. An indefinitely observable moving record is therefore not a stationary finite-aperture record for this step.

## Exact binary–ternary example

Write (d) for the readout coefficient of the transverse component, (G=c^2+2d), and (a=2cd). Use source lists ([-G,a,-ac]) and ([-G,-a,ac]). Each pair of opposite-sign pulses leaves the same terminal reserve: its signed contributions cancel in the reserve update but not in the marked emission. For (c=-3/4) and (d=7/32), the lists are ((-1,-21/64,-63/256)) and ((-1,21/64,63/256)). They have identical slot energies and identical total energy, (76561/65536), without an assumption of orthogonality. After four rounds (t=9/8) in both branches; the youngest packet is zero versus (-21/32). There is no further source feed. The waveforms already carry different signed source phases, so this is not a spontaneous choice from identical global preparations.

`check_fixed_window.py` independently checks 525 exact rational aperture/time cases. It also checks the analytic template norm (q(1-c^{2k})), (q=7/64), in the corresponding finite scalar recurrence. The general kernel theorem fixes the (c^{2n}) dependence; it does not rely on that analytic template formula.

## Boundary and next proof obligation

This is exact equality on this family of fixed, depth-bounded outlet apertures after washout, not equality of complete observation histories, not loss of global information, and not a result about all regional observables on Ω. The already observable marked contrast is not a single physical event or a DRP. A stationary-entry construction must keep a separate readable mark in a region or store that does not simply transport every marked packet out of the selected aperture. The next native test is to map the actual (X_1) port into the protected register with one fixed primitive evolution and prove invariance of the register/readout jointly with continued inlet operation. Algebraic concatenation or an externally timed handoff would not supply that proof.

## Validation

Isolated Lean 4.35.0 target against the 3.0177 source baseline plus named native staged dependencies, not a production merge or full Lake build. See separate axiom audit.
