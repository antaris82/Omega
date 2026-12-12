#!/usr/bin/env python3
"""Exact finite control models for goals, never a Lean proof."""
import json
hom=lambda a:a%5
sec=lambda k:(6*k)%10
kernel=[a for a in range(10) if hom(a)==0]
assert kernel==[0,5]
for a in range(10):
 for b in range(10):
  assert hom((a+b)%10)==(hom(a)+hom(b))%5
for a in range(5):
 assert hom(sec(a))==a
 for b in range(5):assert sec((a+b)%5)==(sec(a)+sec(b))%10
assert all(((9*a+a)%10)==0 for a in range(10))
print(json.dumps({'status':'PASS exact finite control model, not kernel','C10_to_C5':'residue mod 5','kernel':kernel,'hom_pairs':100,'section':'6k mod 10, verified for 25 pairs','inverse':'9n mod 10'}))
