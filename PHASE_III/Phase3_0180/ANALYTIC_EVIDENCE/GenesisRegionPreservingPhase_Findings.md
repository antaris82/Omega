# A finite region-preserving phase probe

This answers the existence question in section 12 of the CNNA 3.0179 report. The witness is not a new scattering cell: it reuses the known binary/senary five-reflection palindrome and transports it to the actual output region of the previously tested delayed phase pair.

Let P be that fixed binary output projection and let Q be the actual senary partner rooted two child steps below its root. The word is Q,P,Q,P,Q, exactly five elementary sector reflections. The cuts are distinct. Its action W satisfies P(Wx)=W(Px) for every state of the ambient Omega Response completion, not just for the tested pair. The first letter alone crosses the region on an explicit actual R249 angle mode. Thus endpoint preservation does not assert that the primitive steps are supported inside that region.

At full capture, the states are e0+e1 and e0-e1 in the same outgoing Haar family. The first row of W on those modes is (-3/5,4/5). The same fixed e0 population has exact unnormalized scores 1/25 and 49/25 (input energy 2). The native strict inequality holds at any chosen inlet delay. For each such finite capture horizon, the prior exact finite buffer theorem also transfers this comparison to a shared finite buffer expression. This does not claim that the entire capture prefix is a primitive word.

No approximation or closure is required for the phase probe itself. No minimal-word result over arbitrary cut alphabets is asserted. The palindrome squares to the identity, so repeated applications do not write a new permanent record. Region-preserving endpoint words and words whose every constituent cut is available strictly inside P are still different operational classes.

## Verification

The 3.0179 report identified the question; the isolated build uses the SHA-verified 3.0177 archive plus the previously audited GenesisRegionalSeparation source. This is not a canonical 3.0179 integration or a full build. Nineteen public endpoints audited, no errors or warnings; no Mathlib, Classical.choice, sorryAx, or native_decide.

Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Release)
dd1e2d63ce55d806a75136ccc2502314bd9755e81b336cf75f7ebb08d8ecce2c  GenesisRegionalSeparation.lean
bfed3707ea0124e78f417a3edc3f92a8474e072ca073dd0c591b6a3f0d1d8d9b  cnna-phase-return/GenesisRegionPreservingPhase.lean
3.0177 ZIP SHA-256: df52240352e26175ff23902cd195cefff90646a29c3a6dbcf3ce83f49d612595
~~~text
'LocalStar.Rootless.ffReturningPhaseWord' does not depend on any axioms
'LocalStar.Rootless.ff_returning_phase_is_five' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_rebase' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_self_adjoint' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_range' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_commutes' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_modes_on_outlet' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_root_row' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_amplitude' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_exact_read' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_final_state_in_region' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_is_primitive_word' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_word_length' does not depend on any axioms
'LocalStar.Rootless.ff_returning_phase_strict_read' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_finite_prefix_read' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_partner_distinct' does not depend on any axioms
'LocalStar.Rootless.ff_returning_phase_first_letter_crosses' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_involutive' depends on axioms: [propext, Quot.sound]
'LocalStar.Rootless.ff_returning_phase_two_more' depends on axioms: [propext, Quot.sound]
~~~
