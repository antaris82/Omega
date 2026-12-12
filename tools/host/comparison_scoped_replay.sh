#!/usr/bin/env bash
# Independent replay of the 78 audited FoilCandidate endpoints, including their transitive proof dependencies.
# Not a replacement for full environment checking. Pinned Lean 4.35.0 exporter syntax.
set -euo pipefail
ROOT=$(realpath "$(dirname "$0")/../..")
OUT=$(realpath -m "${1:?fresh external output required}")
case "$OUT/" in "$ROOT/"*) echo 'Output must be external' >&2; exit 2;; esac
[[ ! -e "$OUT" ]] || { echo 'Fresh output required' >&2; exit 2; }
mkdir -p "$OUT"
export LEAN_NUM_THREADS=1 LEAN_ABORT_ON_PANIC=1
unset LAKE_CHECK_EXPORT
cd "$ROOT/CONTINUUM_RESEARCH/MATHLIB_BRIDGE"
python3 -B "$ROOT/tools/host/check_0200_profiles.py" --static
python3 -B - "$ROOT" "$OUT" <<'PYEND'
import csv,re,sys
from pathlib import Path
root,out=map(Path,sys.argv[1:]); bridge=root/'CONTINUUM_RESEARCH/MATHLIB_BRIDGE'
rows=list(csv.DictReader((root/'RECOVERY_EVIDENCE/HOST_0200/ENDPOINTS.tsv').open(),delimiter='\t'))
expected={r['declaration'] for r in rows if r['scope']=='classical'}
assert len(expected)==78
seen=set(); groups=[]
for p in sorted((bridge/'FoilCandidate').glob('*.lean')):
 names=re.findall(r'^#print axioms ([\w.]+)$',p.read_text(),re.M)
 assert names and len(names)==len(set(names)) and not seen.intersection(names)
 seen.update(names);groups.append('FoilCandidate.'+p.stem+'\t'+' '.join(names))
assert len(groups)==9 and seen==expected
(out/'scope.tsv').write_text('\n'.join(groups)+'\n')
PYEND
printf 'module\texport_exit\tchecker_exit\n' > "$OUT/results.tsv"
while IFS=$'\t' read -r mod decls; do
  read -ra names <<< "$decls"
  echo "=== $mod (${#names[@]} endpoints) ==="
  rc=0; lake env leanexport "$mod" -- "${names[@]}" > "$OUT/$mod.ndjson" 2> "$OUT/$mod.export.log" || rc=$?
  if ((rc)); then printf '%s\t%s\tNOT_RUN\n' "$mod" "$rc" >> "$OUT/results.tsv"; exit "$rc"; fi
  test -s "$OUT/$mod.ndjson"
  rc=0; lake check --from-export "$OUT/$mod.ndjson" > "$OUT/$mod.check.log" 2>&1 || rc=$?
  printf '%s\t0\t%s\n' "$mod" "$rc" >> "$OUT/results.tsv"
  ((rc==0)); grep -F 'Lean default kernel accepts the solution' "$OUT/$mod.check.log"
  (cd "$OUT"; sha256sum "$mod.ndjson" > "$mod.ndjson.sha256")
done < "$OUT/scope.tsv"
[[ $(wc -l < "$OUT/results.tsv") == 10 ]]
echo 'PASS scoped nine-module / 78-endpoint replay (full default environment NOT_RUN)'
