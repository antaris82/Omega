# P55 remaining step (R94)

- Project P55 binary stage scale **kernelgeprüft** (R93C; new combined R216 build pending).
- `P55BinaryGeometricEstimate` **OPEN**.
- The universal rational bound is proved in `R94_BINARY_ERROR_PROOF.md` *for the stated model coordinates*, not for the actual G575 projection.
- To finish Lean: first produce the genuine ternary `OmegaHaarBalancedStage TreeN.one` corresponding to `H` and show its `OmegaHaarStageTrace` for the rebased binary vector. Then identify its lift with the actual `P_d U` via `omegaHaarStageTrace_unique`; only then derive the explicit bin-word potential formula and the bound.
- Do not assume surjectivity of a local/global trace or insert angle mode as a hypothesis while claiming P55.
