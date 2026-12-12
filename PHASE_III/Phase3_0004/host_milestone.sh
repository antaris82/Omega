#!/usr/bin/env bash
set -euo pipefail
echo "Incremental milestone (no global exports). For a full release use host_release_update.sh." >&2
exec bash "$(dirname "$0")/../../tools/host/host_incremental.sh" "$@"
