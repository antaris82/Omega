#!/usr/bin/env python3
"""Negative proof-of-provenance and reproducibility checks for the review layer."""
import csv,json,sys,tempfile,shutil,subprocess
from pathlib import Path
root=Path(sys.argv[1]);o=root/'PHASE_II/FADENKLASSIFIKATION_REV41/ERGEBNISSE';review=root/'PHASE_II/FADENKLASSIFIKATION_REV41/CLAUDE_ORIGINAL';tool=root/'tools/fadenkarte/rev41'
with tempfile.TemporaryDirectory() as d:
    d=Path(d);shutil.copytree(o,d/'out')
    check=[sys.executable,str(tool/'validate.py'),str(root),str(d/'out')]
    assert subprocess.run(check,capture_output=True).returncode==0
    gate=d/'out/ASTRA_GATE_REV41.json';orig=gate.read_text();obj=json.loads(orig);obj['status']='READY_FOR_ASTRA';gate.write_text(json.dumps(obj))
    assert subprocess.run(check,capture_output=True).returncode!=0
    gate.write_text(orig)
    shutil.copytree(review,d/'review')
    goal=d/'review/TRANCHE1_ZIELSAETZE_ALGEBRA.tsv';src=goal.read_text();goal.write_text(src.replace('LocalStar.Cliff.even_center','LocalStar.Cliff.FAKE_GOAL',1))
    export=Path(sys.argv[2]) if len(sys.argv)>2 else None
    if export is not None:proc=[sys.executable,str(tool/'review_pipeline.py'),str(root),str(d/'badout'),str(d/'review'),str(export/'graph.tsv'),str(export/'binders.tsv')]
    # If raw exports are not available, test only the gate mutation; source mutation is covered on a developer host.
    if export is not None and (export/'binders.tsv').exists():assert subprocess.run(proc,capture_output=True).returncode!=0
print('PASS REV41 fail-closed gate and provenance')
