#!/usr/bin/env bash
# R253 consolidation: full audit and current host exports. Historical Rev29 runner superseded.
set -euo pipefail
cd "$(dirname "$0")"
exec bash PHASE_II/CONSOLIDATION_R253/host_check_R253.sh "$@"
