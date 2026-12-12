#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
# Run from freshly unpacked package; do not delete user build caches.
bash CLEAN_HOST_CHECK.sh "$@"
bash tools/refresh_premises.sh
python3 - <<'PYINDEX'
from pathlib import Path
p=Path('CLEAN_HOST_LOGS')
expected={a[1] for line in (p/'environment_export.log').read_text().splitlines() if line.startswith('C\t') and (a:=line.split('\t'))[2]=='theorem'}
actual={line.split('\t')[1] for line in (p/'PREMISEN_AKTUELL/premises.tsv').read_text().splitlines() if line.startswith('T\t')}
assert expected and expected==actual, (len(expected), len(actual), sorted(expected-actual)[:10], sorted(actual-expected)[:10])
print('PASS premise theorem coverage:',len(actual))
PYINDEX
printf 'CLEAN HOST CHECK PASS REV23 CONSOLIDATION (full build, audits, lake check, models, environment and premise export)\n'
