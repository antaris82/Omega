#!/usr/bin/env bash
set -euo pipefail
python3 -B CLEAN_VERIFY.py
python3 -B PHASE_II/PREMISE_ATTACK_REV45/check_policy.py
python3 -B PHASE_II/PREMISE_ATTACK_REV45/test_astra_scope.py
python3 -B PHASE_II/PREMISE_ATTACK_REV45/test_transitive_locks.py
# Also recheck WIT-08 and G773 in the existing host Lean environment.
bash PHASE_II/PREMISE_ATTACK_REV45/STAGED_G773/check_g773_host.sh
lake env lean -DmaxHeartbeats=0 PHASE_II/PREMISE_ATTACK_REV45/G772PremiseConcreteWitnesses.lean

# Targeted review of G774 using existing productive Lean environment; no full rebuild.
lake env lean -DmaxHeartbeats=0 PHASE_II/PREMISE_ATTACK_REV45/STAGED_G774/G774LockBasisConsolidation.lean
