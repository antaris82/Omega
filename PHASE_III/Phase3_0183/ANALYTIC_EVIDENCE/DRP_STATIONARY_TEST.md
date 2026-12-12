# Stationary-drive DRP test on the binary–ternary Ω Response

**Result.** In this existing one-port cell, reversing the sign of the initial exterior memory changes the first resolved emission, but does not change the limiting emitted energy per round. The test uses a preloaded finite inlet for each observation horizon and one fixed Response map per run. It does not reset the memory between pulses. It is not a click-counting or general DRP theorem.

## Native autonomous experiment

Use the named carrier of Phase 3.0177, the existing binary outlet, its disjoint inlet, and the actual ternary partner. The step is the existing two sector reflections followed by the named lateral transport limit. The two reflections flip a disjoint inlet mode twice, so the step itself advances the inlet unchanged; the mouth enters the two-dimensional mixed cell, and all prior outputs move one age away without reentering the cell. No finite primitive-word synthesis of the transport limit is asserted.

For any finite drive list and any starting memory coefficient, `ff_drp_run_train` recursively identifies the exact terminal carrier vector. `ff_drp_fixed_readout` reads each newly emitted amplitude at the **same** unit mode (X_1) and annihilates the remaining inlet, the memory, the current mouth and all older emissions. The older emissions occupy mutually orthogonal ages. The two initial states have identical full binary outlet projection (`ff_drp_same_local_initial`). They have the same supplied train and the same stored energy, with opposite transverse exterior amplitudes. They need not be the same microscopic detector state if the detector boundary is defined to include this transverse mode.

## Exact coefficients and contrast

The native coefficient theorem identifies the mixed angle as (1/8), giving the mouth coefficient (c=-3/4) and the raw memory-to-port coefficient (7/32). Writing the raw memory coefficient as (t=-2h), the native one-step equations specialize to
[
  h_{n+1}=a_n+c h_n,qquad b_n=c a_n-q h_n,quad q=7/16.
]
The memory carries energy (q h_n^2), and the newly emitted mode carries energy (b_n^2). The exact balance is (b_n^2+q h_{n+1}^2=a_n^2+q h_n^2).

Take the same flat inlet (a_n=1) through (N) rounds, with a final inlet slot so the same round theorem applies throughout. Take (h_0=+1) and (h_0=-1), both with initially empty output bank. The first output amplitudes are (-19/16) and (-5/16), hence energies (361/256) and (25/256). For all (Nge1),
[
  overline E_{+,N}-overline E_{-,N}
   =rac{c^{2N}-c^{N}}{N},
qquad
  left|overline E_{+,N}-overline E_{-,N}ight|
   le rac{(3/4)^N(1+(3/4)^N)}{N}.
]
Both means tend to (1), the supplied energy per round. In fact for any common finite drive the integrated energy contrast of opposite initial memories is exactly the difference of the final memory energies, since the incident drive and initial stored energies cancel in the balance. Their final amplitudes differ by (2h_0 c^N), independently of the common drive.

The fixed flux probe is not a persistent one-mode pointer, and the stream is a family of finite packets (supplied energy grows with horizon), not an infinite flat finite-energy vector. The stationary interpretation is a limit of these finite-horizon means. The test does not treat continued external phase injection, several independent output rates, statistical mixtures of sources, or a mechanism yielding one countable event. For comparison with the DRP, the missing object is an independently defined detector response event and its count per horizon, not another name for the squared amplitude.

## Validation

- Lean 4.35.0; SHA-256 verified 3.0177 archive: `df52240352e26175ff23902cd195cefff90646a29c3a6dbcf3ce83f49d612595`.
- `GenesisDRPStationaryPort.lean`: ten audited native endpoints, only `propext` and `Quot.sound`. The two previously delivered supplemental dependencies are `GenesisMixedRecord.lean` and `GenesisRecordAperture.lean`. The targeted dependency build rebuilt 44 modules and reused 1,032 source-matched caches. No full build.
- `GenesisDRPStationaryScalar.lean`: ten audited independent exact rational endpoints, Lean Std only. Its `grind` proofs use `Classical.choice`; this companion is not imported by the native module. The exact numerator identity and the uniform numerator bound 2 are checked in Lean. The sharper displayed estimate and the limit follow analytically from (|c|=3/4); there is no formal real-limit proof here.
- The DRP is stated in [Neumaier and Stör, §4.3–4.4](https://www.mdpi.com/1099-4300/28/11/1265) in terms of mean event rates, not energy flux.
