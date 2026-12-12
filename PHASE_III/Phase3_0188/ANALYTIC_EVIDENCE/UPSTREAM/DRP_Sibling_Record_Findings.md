# A protected record of the sibling phase on the global Ω-Response carrier

## Construction

Both source modes are the actual unit Haar modes in the edge-disjoint binary child cuts. Let (u) be the left mode and (U) the previously checked word of three primitive reflections. The record port is coupled to the unit response mode (w=U^{-1}u). In particular, its amplitude on the initial source is the same one as in the original left readout after (U):

$$
c(a,b)=\langle w,a e_L+b e_R\rangle=\tfrac23 a-\tfrac1{18} b.
$$

Place the inlet and outlet in a sibling branch of the parent of the source anchor, using the successor of the actual incoming address label. Its cuts are edge-disjoint from all three operation cuts and both initial readout cuts. No arity is removed from the global carrier. The site uses the geometry of the existing exterior block construction; the two site definitions needed here have been restated to avoid an unrelated compile defect in the archive's raw `GenesisOutletBlock` candidate.

The writer is the existing Response rank-one reflection in (w-X_0), where (X_0) is the initial outlet mode. Both vectors are unit and orthogonal, so the writer swaps them. A previously constructed reversible lateral shift follows it. The same full round (T) is then iterated, without any intermediate readout, reset, state-dependent switch, or changes in timing. This is a fixed engineered round on Ω-Response, not an intrinsically selected evolution law or a finite primitive-word synthesis of the writer and the lateral limit.

## Exact conclusions

For every (x=a e_L+b e_R), let (r=x-cw). The complete global orbit is (T^{n+1}x=r+cX_{n+1}) for all finite (n\geq0). The remainder is fixed, has zero projection onto the register, and never starts another write. The emitted mode advances to a distinct orthogonal age at every round and has zero projection onto either of the original binary boxes at every age. Each round is globally energy preserving and has an explicit two-sided inverse.

A single fixed projection onto the **entire** outlet cut reads exactly (cX_{n+1}), hence energy (c^2) at all subsequent rounds. A projection onto only the first written mode does not read it after the first round: its coordinate is exactly zero from round two onward. This is persistence in a fixed region, not persistence at one fixed mode.

The normalized coefficients of the routing law are (2/3,-1/18); for the unnormalized matched pair (a=1/18), (b=\pm2/3), the two separate sign-insensitive source readings agree. The common initial total energy is (145/324). The same initially blank record cut subsequently stays dark for one input and holds (4/729) for the other. The exact numerical equalities are a separate rational substitution; Lean proves the native symbolic amplitude, the all-round equality, and exact zero versus nonzero. The two inputs need not and do not form an orthogonal discrimination pair.

## Measurement boundary

The coupling determines **which signed global component** is written; the state determines its amplitude. A regional zero is cancellation in that component, not a disappearance or collapse. Durability does not discretize the continuum of amplitudes or select an individual counted event. The construction provides neither a new DRP derivation nor a detector energy reservoir. Nor is the persistence theorem a uniform-in-time bound for a single finite truncation of the exact lateral limit.

## Verification

Thirteen named theorems checked in Lean 4.35.0 against selected dependencies from the 3.0177 archive and the separately delivered `GenesisDRPSiblingBoxes.lean`. No Mathlib, classical choice, `sorryAx`, or native decision axiom. Archive 3.0187 was reported but its full source ZIP was not available via Library; there is no claimed integration or whole-project build for it. To port, put both sibling modules in the intended phase and update the `GenesisDRPSiblingBoxes` import if the production module namespace differs.
