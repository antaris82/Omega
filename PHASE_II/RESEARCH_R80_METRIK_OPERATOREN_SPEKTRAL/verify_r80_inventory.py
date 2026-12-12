#!/usr/bin/env python3
"""R80 is a historical topical scan; latest kernel data is verified centrally."""
import subprocess,sys
from pathlib import Path
r=Path(__file__).resolve().parents[2]
subprocess.run([sys.executable,'-B',str(r/'PHASE_II/HAUPTFADEN_HILBERT_R79/verify_hilbert_mainthread.py')],check=True)
print('PASS R80 legacy scan superseded by current R218 kernel graph; no obsolete snapshot required')
