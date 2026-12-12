#!/usr/bin/env python3
"""Compare the complete vendor and bridge source delta to an input CNNA ZIP."""
import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("baseline", type=Path)
parser.add_argument("--root", type=Path, default=Path("."))
args = parser.parse_args()
prefix = "CNNA_Phase_3.0125/CONTINUUM_RESEARCH/MATHLIB_BRIDGE/"
roots = {"Kinematics", "Dynamics", "Bridge", "Phase3_0125"}
with ZipFile(args.baseline) as z:
    old = {
        x[len(prefix):]: z.read(x)
        for x in z.namelist()
        if x.startswith(prefix) and x.endswith(".lean")
        and x[len(prefix):].split("/")[0] in roots
    }
new = {
    x.relative_to(args.root).as_posix(): x.read_bytes()
    for root in roots for x in (args.root / root).rglob("*.lean")
}
removed = old.keys() - new.keys()
if removed:
    raise SystemExit(f"Refusing a migration that silently drops sources: {sorted(removed)}")
def sha(data):
    return hashlib.sha256(data).hexdigest()
print("path\tstatus\tbaseline_sha256\tcurrent_sha256")
for x in sorted(new):
    if old.get(x) == new[x]:
        continue
    print(f"{x}\t{'edited' if x in old else 'added'}\t{sha(old[x]) if x in old else '-'}\t{sha(new[x])}")
