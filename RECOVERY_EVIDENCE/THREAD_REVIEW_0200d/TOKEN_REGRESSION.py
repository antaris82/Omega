#!/usr/bin/env python3
"""Regression examples for the corrected lexical subject matching. No semantic claim."""
import importlib.util
import re
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError('Assertions required')
sys.dont_write_bytecode = True
root = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('reconstruct_threads', root / 'tools/fadenkarte/reconstruct_threads.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
negative = {'Lie':['HaarFamilies','HaarLevelMultiplier','SpectralMultiplier'], 'Cover':['Recovery'], 'Angle':['Rectangle','Triangle'], 'Tetra':['finiteTrace','CoordinateTrace'], 'lpo':['KernelPositivity','ballPot','LevelPot'], 'Metric':['Symmetric','Geometric'], 'Variance':['Invariance','Covariance'], 'Presentation':['Representation'], 'Counting':['Accounting'], 'Rational':['Irrational'], 'Fold':['Manifold'], 'Charge':['Discharge'], 'Canonical':['Noncanonical']}
for rx,names in negative.items():
    for name in names:
        assert not m.token_search(re.compile(rx,re.I),name), (rx,name)
for rx,name in [('Lie','HaarLieAlgebra'),('Cover','FiniteCover'),('LPO','omegaAllFirstHit_iff_LPO'),('Metric','FiniteMetric'),('Angle','p3AngleBridge'),('Tetra','G720Tetrahedron')]:
    assert m.token_search(re.compile(rx,re.I),name,strip=True), (rx,name)
for rx,name in [('FiniteChild','InfiniteChild'),('Metric','Ultrametric'),('Cofinal','Noncofinal')]:
    assert m.token_search(re.compile(rx,re.I),name,re.compile(name,re.I)), (rx,name)
print('PASS',sum(map(len,negative.values())),'negative token cases, 6 positive and 3 explicit compound cases')
