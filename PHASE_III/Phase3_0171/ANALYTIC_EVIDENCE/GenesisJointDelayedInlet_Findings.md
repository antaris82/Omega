# Delayed inlets and transport after the controlled write

Baseline: CNNA 3.0170 Joint Composition, SHA-256
`eebb017c9b81e22cb488cdedacfec78e0d2f8d492b0c31028284fc10e5f14a7e`.
This module imports the previously audited 3.0170 joint-composition module with its three proof-only repairs. All constructions are on the named Ω Response carrier. This is a detached Lean 4.35.0 check, not a production edit or full build.

## The same operation admits arbitrarily delayed inputs

Write (F) for the actual forward longitudinal transport and (G=F^{-1}). At a fixed anchor `z`, take two distinct chosen defect indices `n,m`, let (V_n,V_m) be the existing joint gates, and use the single step (W=F^2 V_m V_n) throughout. Let (d_a) be the actual unit defect in the prepared layer at index `a`. The module constructs the unit inlet (x_{a,d}=G^{2d}d_a) for any intrinsic natural delay `d`.

Before the prescribed arrival, the *entire* detector sector (P_z) annihilates the state. Every fixed readout supported there is therefore dark before arrival. The proof uses existing nested cuts and their exact transport covariance, not an assumed spatial cutoff. Both gates fix every state exterior to this sector. Forward transport therefore removes exactly one delay per application until (W^d x_{a,d}=d_a). The equality is on the full carrier, so every later readout, even one not supported in (P_z), has the same tail as the corresponding prepared state, shifted in step count. This does not claim that a separately observed inlet, or an externally known excitation time, cannot distinguish the preparations.

For the selected index `n` with `m ≠ n`, at age (d+1) the state is exactly (F^2) of the pointer-layer defect. The actual *fixed* layer projection (K_{z+3}) reads the entire unit energy at this hit. Subsequently the state is exactly the forward-transport orbit of that same record: both gates act trivially throughout the deeper sector. This certifies the moving record at every finite intrinsic age; an infinite parity projection and fixed-region persistence are not asserted by the module.

## What this excludes

Initial darkness of the detector, even paired with any finite length of a dark prehistory, does not certify local preparation or rule out a deceptive future write. Positive-delay inlets are exactly orthogonal to the prepared defect layer and lie outside the detector's parent sector. Requiring support in (P_z) excludes these particular inputs but is not yet a derived global admissibility rule. It does not show that no nuisance preparation inside that sector can imitate a write. The next comparison needs both a genuine localized preparation and an admissible nuisance given independently of the desired output. No independent signal exit, reservoir amplification, physical time, click or rate is inferred.
