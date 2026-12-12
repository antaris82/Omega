from pathlib import Path
import sys,re
ROOT=Path(__file__).resolve().parents[2]
paths=['PHASE_II/RESEARCH_R224_P55_COMPLEX_SPECTRUM/R224_P55ComplexFrame.lean', 'PHASE_II/RESEARCH_R225_P55_SPECTRAL_IDEMPOTENTS/R225_P55SpectralCoordinates.lean', 'PHASE_II/RESEARCH_R226_P55_SPECTRAL_PROJECTORS/R226_P55SpectralProjectorLaws.lean']
imports=[];bodies=[]
for p in paths:
 lines=(ROOT/p).read_text().splitlines()
 for l in lines:
  if l.startswith('import ') and l not in imports:imports.append(l)
 bodies.append('\n'.join(l for l in lines if not l.startswith(('import ','#print axioms '))))
names=Path(__file__).with_name('R226_ExpectedProfiles.txt').read_text().splitlines()
Path(sys.argv[1]).write_text('\n'.join(imports)+'\n'+'\n'.join(bodies)+'\n'+'\n'.join('#print axioms '+n for n in names)+'\n')
