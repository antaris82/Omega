# Orthogonal sources and autonomous phase loading

## Actual Ω Response

Use the existing binary–ternary `ffRecordMixedStep` throughout; no switching after preparation. Write (Y_0,Y_1) for the first two geometric inlet modes, ordered chronologically, and (X_0,X_1) for the outlet mouth and first fresh record mode. The two sources are (Y_0+Y_1) and (-Y_0+Y_1). Their inner product is zero and their squared norms are both 2. They start in the inlet alone: the transverse reserve and outlet cut are empty. No reserve phase is preloaded. Each input slot carries the same energy in both runs.

After two rounds the vector on the geometric aperture through age zero is exactly (X_0) in both cases. The new transverse coordinates are (-2,+2), with (q=7/64) and reserve energy (7/16). The first completed radiation packet carries identical energy (9/16) in both cases, but opposite signed amplitude. Thus the whole signed outlet history does distinguish the runs; the fixed mouth aperture and the earlier energy readings do not. In particular this is not a claim of indistinguishability for the full outgoing cut, or at every earlier round for signed readout.

At the next iteration the first new output amplitudes are (-19/16,-5/16) respectively. With no remaining external pulse, the common mouth contribution is 1 in energy units. The first run emits (361/256), drawing (105/256) from the loaded transverse reserve. The second emits (25/256), increasing that reserve by (231/256). The Lean statement gives the exact output in terms of the native rational coefficients; the displayed fractions are independently checked in the accompanying script. The net balance is an identity of the actual-carrier reserve energies before and after the step, not an assignment based on the sign of a component.

## Exact zero versus nonzero, longer candidate

The exact scalar check uses the same port recurrence (e=ca+dt, t'=-2a+ct), with (c=-3/4,d=7/32). Take the common prefix ((120,90,28,21,8,6)) followed by ((-180,105,-140)) or ((180,-105,-140)). Each common prefix pair resets the transverse coordinate algebraically to zero through the same coupling, not via a reset operation. The common contribution to the source pairing is 43425 and the two reversed pulses subtract exactly 43425. The inputs have identical slot energies and identical prior emitted energies. Both runs show the same mouth just before the test and have transverse reserve 25200. The final emission amplitudes are exactly 0 and 210. The corresponding reserves are 44800 and 700. This nine-pulse arithmetic witness is checked using exact fractions; the explicit nine-slot synthesis and full pairing are not new kernel endpoints in this addendum.

## Scope

The coupling generates the sign of the transverse component from a purely geometric inlet. The upstream relative source phase remains prepared, not selected by Ω. A signed observation of earlier radiation can resolve the alternatives. The transverse reserve is dynamically loadable and can release more than the last pulse contributes, but is not a metastable ready state; no long lifetime, preferred source phase, protected terminal detector label, single event rule, or DRP follows. The results are an isolated review on 3.0177 with staged native dependencies, not a production build of 3.0185.
