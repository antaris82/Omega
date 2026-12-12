# Phase-dependent depletion of an actual Ω Response reservoir

This module uses the existing binär–ternär mixed step and its transverse
memory, on the same global Ω Response carrier as the source. It imports the
previous native port and aperture modules, not a new scattering rule.
The calculation concerns the two-dimensional port carrier. The word
“reservoir” below means energy in the exact orthogonal complement of
the original binary cut, identified with the transverse memory for
the exhibited states. It is not assumed to be a localized thermodynamic
reservoir or a metastable apparatus.

## Equal local preparation, different reserve balance

Let (x_pm=7X_0pm24Z_perp). These states have the same full binary
cut vector, the same global energy (112), and the same reserve energy
(63), while the designated inlet and depth-one output are initially both
dark. The original binary cut has energy 49 in each of the two states.
Only the sign of the outside transverse amplitude differs.

| Initial transverse sign | Output amplitude | Reserve before | Reserve after | Reserve change |
| --- | ---: | ---: | ---: | ---: |
| (+) | 0 | 63 | 112 | +49 |
| (-) | (-21/2) | 63 | (7/4) | (-245/4) |

In the release branch the depth-one output energy is (441/4). It exceeds
the entire initial binary energy by (245/4), exactly the measured loss
on the complementary reserve. This is not a relabelling of the outgoing
energy alone: the native identity balances both orthogonal sectors.
The companion integer file checks the displayed fractions after clearing
denominators.

## Why this is not yet a detector trigger

The relative phase change is invisible to the initial binary vector, but
it is not a small global perturbation. Its squared global energy distance
is 252, four times the original reserve. Moreover the quiet branch is
not an equilibrium: it stores all 49 units of binary energy in the
complement. With no mouth drive, a nonzero transverse memory cannot be
exactly dark at the outlet of this cell. The example therefore
demonstrates phase-controlled depletion by an ordinary interaction,
not a metastable ready state activated by an arbitrarily weak input.

The next discriminating construction is a larger protected reserve
whose untriggered orbit actually retains energy, combined with a
separate channel that changes depletion without silently changing the
initial reserve itself. Global smallness, regional smallness, and a
stable no-signal baseline must be checked separately. Neither an event
threshold nor a stochastic event rule is assumed here.

## Verification

15 native endpoints and four separate integer arithmetic endpoints were
kernel-checked in Lean 4.35.0. The native depletion theorem proves the
strictly positive exact expression ((21/2)^2-7^2); the independent
integer certificate reduces the energy ledger to (245/4). Native
axioms are only `propext` and `Quot.sound`. The two source modules
are independent of each other and no full project build was run.
