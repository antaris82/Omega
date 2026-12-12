#!/usr/bin/env bash
set -euo pipefail
for exe in lean lake python3 bwrap git realpath sha256sum; do
  command -v "$exe" >/dev/null || { echo "Missing host dependency: $exe" >&2; exit 2; }
done
lean --version | tee /dev/stderr | grep -F 'version 4.35.0' >/dev/null
lean --version | grep -F 'eb6cafb729' >/dev/null
lake --version
python3 -B -c 'import tomllib, sympy; print("Python dependencies OK")'
/usr/bin/time --version | grep -i GNU >/dev/null || { echo 'GNU time required at /usr/bin/time' >&2; exit 2; }
echo 'PASS host preflight (sandbox runtime checked by lake check)'
