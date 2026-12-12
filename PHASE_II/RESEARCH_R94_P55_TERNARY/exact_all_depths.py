#!/usr/bin/env python3
"""Independently check exact finite examples; universal inequality proof is in R94_BINARY_ERROR_PROOF.md."""
from fractions import Fraction as F
import sys
limit=int(sys.argv[1]) if len(sys.argv)>1 else 100
assert limit>0
for k in range(limit):
 vals=[F(-1,8)] if k==0 else [F(-7,8*2**k)+F(3,4*3**k),F(-1,8*2**k)]
 for e in vals:
  assert e*e <= F(49,64*4**k),(k,e)
print('PASS exact arithmetic samples for',limit,'depths; universal proof documented separately')
