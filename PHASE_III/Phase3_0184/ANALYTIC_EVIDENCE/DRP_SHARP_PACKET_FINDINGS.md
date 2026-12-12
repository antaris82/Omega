# Sharp, transport-covariant DRP record packets

## Change relative to 3.0183

The last two-channel test used the half-sum and half-difference against a unilateral age shift. Those positive effects need not be orthogonal on a finite bank. The new construction resolves disjoint pairs of consecutive output ages (X_{j+1},X_{j+2}), on the same global Ω Response carrier and in the same bank as the actual driven cell. The two projections are now sharp, with no monitoring or reset step.

Write (v_+=X_{j+1}+X_{j+2}), (v_-=X_{j+1}-X_{j+2}), and (P_pm x=rac12langle v_pm,xangle v_pm). Lean checks (P_pm^2=P_pm=P_pm^*), (P_+P_-=P_-P_+=0), and orthogonality also between packets on disjoint age pairs. The minus projection is exactly half the defect of the existing dyad swap of the two ages. This identifies the projection with an existing Response operation in the operator algebra; it is not a new synthesis by finite primitive sector reflections.

For bank entries ((a+d,a-d)), the actual projections give (a v_+) and (d v_-), with exact energies (2a^2,2d^2). Thus a pure constant or alternating packet has exactly one occupied record line. Starting the pairing one age later just swaps the alternating sign and leaves both energies unchanged for stationary two-tone data. A general coherent input with both components still occupies both lines; sharp orthogonal readout does not imply a single classical outcome.

## Retention and next proof obligation

Under the actual mixed Response step (T), the native identity is (T P_{j,pm}=P_{j+1,pm}T) on the full carrier. Thus labels persist in the moving records; this is not yet a fixed local register. A disjoint pairing gives distinct orthogonal record slots, but no choice of physical pairing origin or event count is asserted. The next constructive test is an exact transfer from these two packet lines into the fixed protected record channels, preserving disjointness and excluding false records from admissible exterior preparations. Counting both nonzero components of a coherent input would not prove the DRP.

## Verification

Lean 4.35.0. Fifteen native endpoints audited: only propext and Quot.sound, no classical choice or Mathlib. Targeted baseline is the hash-verified 3.0177 archive (SHA-256 df52240352e26175ff23902cd195cefff90646a29c3a6dbcf3ce83f49d612595), with the prior supplemental DRP modules and their dependencies. Targeted dependency run: 49 rebuilt modules, 1,032 source-matched caches. No full build or claim of 3.0183 integration.
