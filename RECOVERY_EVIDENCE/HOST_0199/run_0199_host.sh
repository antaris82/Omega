#!/usr/bin/env bash
set -euo pipefail
X=/home/claude/p3hc/xp; W=/tmp/CNNA_0199_Integration; OUT=/tmp/CNNA_0199_HOSTLOGS
export PATH=/home/claude/lean/lean-4.35.0-linux/bin:$PATH LANG=C.UTF-8
[[ ! -e $W && ! -e $OUT ]]
lean --version | grep -F 'version 4.35.0'
PFX=$(mktemp -d); trap 'rm -rf "$PFX"' EXIT
unset PYTHONPATH PYTHONHOME PYTHONUSERBASE PYTHONSTARTUP; export PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
cd $X/CNNA_Phase_3.0198
python3 -I -B -X pycache_prefix="$PFX" verify_recovery.py 5513cf82263fa078a3d2ef5aae0e11fcd6b1f9fa682d23e4d75a5a7e25201571
cd $X
python3 -I -B -X pycache_prefix="$PFX" PHASE_0199_REVIEW/prepare_0199.py $W
mv /home/claude/p3hb/cache_lake $W/.lake
mkdir -p $OUT; cd $W
bash tools/host/host_incremental.sh "$OUT/integration" --baseline RECOVERY_EVIDENCE/HOST_0197/run/integration/HOST_BASELINE.json --premises --graph
bash tools/host/isolated_delta.sh Phase3_0199 "$OUT/delta"
printf 'PASS integration and isolated delta\n' > "$OUT/INTEGRATION_DELTA_PASS.txt"
