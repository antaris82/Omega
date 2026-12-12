# Independent core and continuum build lifecycles

## Scope and responsibility

The CNNA root is the constructive producer. Claude validates the mathlib-free
core, intrinsic bridge data and proofs, and the existing named fail-closed
audit, with only `propext` and `Quot.sound` permitted. No Mathlib installation,
cache access, external experiment build or classical axiom is required.

The downstream Lake package is the consumer, owned for build validation by
Dot. It pins Lean 4.35.0 and Mathlib v4.35.0, imports LocalStar in one direction,
and has a distinct mathematical axiom policy allowing `Classical.choice`. Native mathematical declarations exclude it; the technical native audit has a separate explicit allowlist.
The historical 3.0125 successful vendor audit covers 15,485 declarations; the separate
`lake check` was sandbox-blocked. The comparison build is not a new verdict
for all CNNA default targets. No new mathematical theorem is asserted by this
packaging step.

## Normal research round

1. Add and validate mathlib-free CNNA modules, including intrinsic data,
   algebraic laws, constructive completions and interface theorems, in the
   existing core workflow. Do not insert Mathlib or external ports into the
   core Lake configuration, registry of kernel proofs or core axiom profile.
2. From the project root, run the static downstream scope check:

   `python3 CONTINUUM_RESEARCH/MATHLIB_BRIDGE/tools/comparison_status.py`

   `COMPARISON_SNAPSHOT_MATCH` means the pinned source/configuration/evidence
   scope is unchanged. This reuses the HOST_0200b source snapshot and HOST_0200c reproduced build, audit and scoped endpoint verdict, not a fresh
   kernel run. New independent core modules outside the imported closure do
   not require a downstream build. The check is not an authoritative Lean
   import parser, executable cache check, or substitute for an audit.
3. Keep the two statuses separately: core host result and downstream snapshot
   match/revalidation required. A downstream revalidation requirement is not
   a failure of a valid core build. Claude may continue all core work without
   waiting for Dot. CLEAN_VERIFY remains a static package integrity check.

## Downstream revalidation

Dot must revalidate when the pinned comparison sources, actual transitive
CNNA dependencies, relevant package configuration, toolchain, lockfile, or
comparison audit change, or when new classical consumer theorems are needed.
Use the pinned dependencies and incremental Lake builds in a persistent
workspace. A source change need not rebuild unrelated Mathlib modules.
Retain actual command logs, exit codes, and allowed axiom profiles. Do not
replace the frozen baseline merely by rehashing a changed source tree.
Keep the original GitHub source provenance and migration delta intact; later
consumer releases need their own verified source provenance. The static
scope check deliberately flags unexpected or unresolved imports and duplicate
core/comparison module names.

## Current comparison port

The original temporary MarkedChart and marked algebra copies have been retired in the current tree. The original 3.0125 verdict remains evidence for its pinned source hashes. The nine `FoilCandidate` files are registered and host-built after the exact oscillator patch. HOST_0200b additionally confirms the 128-file vendor cleanup; its independent full comparison export was resource-blocked. HOST_0200c passed the scoped independent replay of all 78 endpoint closures, not a full environment replay. See the [bridge contract](BRIDGE_CONTRACT.md) and [replay instructions](../../tools/host/README.md) for 0200 reproduction.

## Archive boundary

Keep experiment Lean sources, license notices, current reproducible Lake
configuration, original source provenance, current migration record and
current build evidence. No bundled `.lake`, Mathlib checkout, old experiment
papers or historical vendor snapshots. The archival ZIP itself cannot provide
a ready-to-run Mathlib cache; a fresh downstream host needs its own dependencies.
