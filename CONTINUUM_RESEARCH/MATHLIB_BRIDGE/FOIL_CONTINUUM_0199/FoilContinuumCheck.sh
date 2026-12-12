#!/usr/bin/env bash
set -euo pipefail

src="$(cd "$(dirname "$0")" && pwd)"
out="${1:?Pass a new or existing writable directory for the five detached oleans}"
mkdir -p "$out"
out="$(cd "$out" && pwd)"
export LEAN_PATH="$out:${LEAN_PATH:?Set LEAN_PATH to the patched CNNA 3.0199 modules, existing CNNA number evaluation bridge, and Mathlib 4.35.0 oleans}"
lean --version
for module in FoilNativeFlow FoilClassicalBoundary FoilClassicalFlow FoilAngleBridge FoilFlowBridge; do
    printf '\nChecking %s\n' "$module"
    lean -j2 --root="$src" -o "$out/$module.olean" "$src/$module.lean"
done
