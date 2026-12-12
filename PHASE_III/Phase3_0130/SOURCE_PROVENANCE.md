# Source provenance

`Phase3_0129/DarkWindowError.lean` adopts the statements and proof scripts of Claude's `Phase3_0128_HOSTTEST_DarkWindowError.lean` (retained in Phase3_0129/HOST_EVIDENCE). The source is intentionally unchanged to preserve the verified hash.

`MonotoneDiagonal.lean` is byte-identical to Claude's 3.0129 host test. `ArityCofinality.lean`, `EssentialSign.lean` and `DiagonalWindow.lean` originate in Dot's detached 3.0128 review archive. Only the local import `ArityCofinality` was qualified in `DiagonalWindow.lean`. Original evidence is retained in HOST_EVIDENCE. All adopted modules require the joint staged audit; the four WindowTransport declarations are new static candidates. No new kernel run is asserted.
