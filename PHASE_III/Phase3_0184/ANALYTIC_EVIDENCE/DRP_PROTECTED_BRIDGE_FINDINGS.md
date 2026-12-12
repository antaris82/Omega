# Fixed-cut protection for the sharp DRP record packets

## Geometric construction

At the same sideways Ω node as the binary source, use the actual six-ary sectors with child labels 2, 3, 4 and 5. The existing paired lateral carrier shifts the output arms at labels 2 and 4 and uses 3 and 5 as its two inlets. The binary source uses only labels 0 and 1, and its foreign sector starts further down the binary output cone. The native proof verifies exclusion of the foreign cut as well as both binary cuts. The original mixed step acts identically on **each entire register output sector**, not only on the test vectors. The combined advance preserves both fixed output sectors.

Each source packet line (sum and difference of two neighboring output ages) has squared norm two. The matching register line is the sum of the first two age modes in its output arm and has the same norm. The write map is a pair of finite-rank dyad swaps between these orthogonal lines, with the factor one half dictated by the squared norms. The map acts on the full actual Ω carrier. The swaps belong to the response operator algebra; no finite word of primitive sector reflections for them is claimed.

## Exact write and retention using one fixed round

Let one round be the write map followed by two combined advances, each consisting of the original mixed step and the paired lateral shift. The fresh source bank pair `[a+d,a-d]` is written as the amplitudes (a,d) on the corresponding register packets, initially at ages 0 and 1. The two advances move that pair past the writing window to ages 2 and 3. From then on the identical round, including its write map, leaves the record in its assigned register and moves it two ages farther on each round. There is no write-once switch or reset on this trajectory. A new prepared packet can be written while the older record is present, with exact superposition of the new and aged record.

The two readout projections themselves are **fixed spatial sectors**. A written packet moves inside its sector, and the fixed cuts read (2a^2) and (2d^2) at every subsequent round. Pure packets give a durable one-label record; a coherent input with both amplitudes gives two durable nonzero entries. Stability and exclusivity are thus different requirements even in the native realization.

## Boundary of the result

The proof concerns exact fresh output pairs, record sectors, and their finite superpositions. It does not yet identify the complete driven source plus writer orbit for arbitrary inlet trains; the interaction with unprepared register inlets and the possibility of false records are separate questions. The two-advance block is a chosen construction, not a derivation of physical time or a preferred pairing origin. No event statistics or collapse is assumed or proved.

## Verification

Lean 4.35.0. Fourteen native endpoints audited, only propext and Quot.sound, no Mathlib or classical choice. Isolated build of the new module using the verified 3.0177 archive (SHA-256 df52240352e26175ff23902cd195cefff90646a29c3a6dbcf3ce83f49d612595), previous sharp-packet overlays, and Phase3_0174.GenesisPairedLateralEntry. No full build or production integration.
