import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'Phase3_0158/ANALYTIC_EVIDENCE'))
import sympy as s
from observability import stacked
C,L=stacked(2,6)
for k in range(C.cols//2):
    l=C[:,2*k]; r=C[:,2*k+1]
    print(f'delay {k+1}: left footprint {list(l)}  right footprint zero: {r==s.zeros(4,1)}  left nonzero: {l!=s.zeros(4,1)}')
Ls=[C[:,2*k] for k in range(1,C.cols//2)]
print('left footprints for delays>=2 span rank', s.Matrix.hstack(*Ls).rank())
