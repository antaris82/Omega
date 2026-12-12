#!/usr/bin/env bash
set -euo pipefail
# Run from the full project's root with the existing Lean 4.35.0 .olean environment.
lake env lean -DmaxHeartbeats=0 PHASE_II/PREMISE_ATTACK_REV45/STAGED_G773/L2CodesImportProbe.lean
lake env lean -DmaxHeartbeats=0 PHASE_II/PREMISE_ATTACK_REV45/STAGED_G773/G773TransitiveLockWitnesses.lean
