#!/usr/bin/env python3
import copy,json
from collections import Counter
from verify_knowledge_delta_chain import REG, GRAPH, check, digest, records_of
r=json.loads(REG.read_text());g=GRAPH.read_bytes();h=digest(g);counts=dict(Counter(x.split(b'\t',1)[0].decode() for x in g.splitlines()))
assert check(r,h,counts,graph=g)
def reject(f):
 try:f()
 except (AssertionError,KeyError):return
 raise AssertionError('mutation accepted')
rs=records_of(r);key=rs[0][0];bad=dict(r);bad[key]=dict(r[key]);del bad[key]['knowledge_delta'];reject(lambda:check(bad,h,counts,graph=g))
bad=dict(r);bad[key]=dict(r[key]);bad[key]['knowledge_delta']=dict(r[key]['knowledge_delta'],old_hash='0'*64);reject(lambda:check(bad,h,counts,graph=g))
reject(lambda:check(r,'0'*64,counts,graph=g));reject(lambda:check(r,h,counts,graph=b'X'+g[1:]));reject(lambda:check(r,h,counts,graph=g+b'\n'));reject(lambda:check(r,h,dict(counts,N=0),graph=g))
assert check(r,h,counts,graph=g);print('PASS 6 bounded checkpoint/append mutation controls; no claim of external signature')
