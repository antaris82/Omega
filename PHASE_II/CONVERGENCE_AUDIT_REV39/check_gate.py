from pathlib import Path
import subprocess,sys,tempfile
root=Path(__file__).resolve().parents[2]
folder=Path(__file__).resolve().parent/'REV38_ERSTLAUF_SNAPSHOT'
subprocess.run([sys.executable,str(root/'tools/fadenkarte/convergence_gate.py'),str(root),str(folder),tempfile.mkdtemp(prefix='cnna_convergence_gate_')],check=True)
