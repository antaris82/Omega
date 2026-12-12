# English documentation migration plan (mandatory before Astra)

## Source inventory baseline

The Rev41 source archive contains 74 Markdown documents (299,596 UTF-8 bytes): 67 classified as German-dominant, 6 as mixed/technical, and 1 as English-dominant by a deliberately simple lexical heuristic. This is a **triage** result, not a linguistic review. The complete original inventory is `LANGUAGE_INVENTORY.tsv`. The 77 MB `RESEARCH_REGISTRY.json` contains mixed-language field values, including historical quotations and evidence text; this inventory **does not certify it as English**.

Most of the 1,500 Lean files are written using English Lean identifiers and no substantial German prose. The two `Growth`-named modules and numerous legacy parent/`Birth` identifiers require **semantic annotation**, not immediate deletion.

## Translation phases

**P0 — current author-facing interface.** Produce faithful English versions of the active README, the R21 architecture contract, current thread/review instructions, research status conventions, all six Future Research cards and their index, and the current core evidence about assumptions. The new English overview files in this folder provide a starting point but are **not** faithful translations of all legacy files.

**P1 — research ledger.** Introduce English display labels and English explanatory abstracts for every reviewed discipline, complex, thread and nested subthread. Preserve original identifiers and exact Lean names. Translation must never alter a theorem's quantifier scope or promote a conditional implication.

**P2 — historical evidence.** Keep raw German primary reports in immutable historical folders with clear English headers/index entries and a traceable source hash; translate historical prose only when it is required for a claim or paper. Historical text may be archived in German **only if** the agreed publication/Astra input policy permits it and its mathematical content is fully represented in an English reviewed record. No silent exclusion of evidence.

**P3 — publication data.** For every paper-level claim, require an English scope statement, a complete checked signature, explicit additional principles, source anchor, kernel axiom profile, any non-uniqueness/obstruction, and a reviewed status of originality. A statement under review cannot be called `publishable` merely because its source contains `theorem`.

## Why automatic word replacement is prohibited

Some German records are embedded in escaped JSON strings, theorem excerpts, or historical source citations. Replacing words globally would mutate primary evidence and potentially break hashes, reproducibility and exact source correspondence. Likewise changing `growth` to `expansion` globally could change a genuine mathematical parent relation into an unsupported temporal or geometric assertion.

## Pre-Astra exit criteria

- A reviewed English reading surface covers **all active** theorem/assumption/thread statements that Astra will process; untranslated source material is either English-abstracted with verified equivalence or explicitly excluded with a reason and completeness impact.
- The entire 70-thread catalog and all reviewed relationships carry English display names, not merely German machine labels.
- The 103 tranche-2 decisions are merged into a versioned reviewed-membership layer, with sources and status; all older memberships still under review remain identified.
- The giant Registry's relevant non-English narrative fields have a versioned English projection, with deterministic mapping and no lost scope/condition.
- `growth`, `birth`, `dynamics`, `history` and related terms have exact mathematical definitions and publication-safe aliases; the static primitive Ω carrier is not presented as temporally generated.
- Every output comes with input source hashes and a reproducible generator; the pre-convergence gate is **fail closed** until verified.

**Current gate:** NOT_READY. This Rev42 package is a substantial documentation and terminology start, not completion of the bilingual backlog.
