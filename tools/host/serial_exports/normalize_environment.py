#!/usr/bin/env python3
"""Reconstruct cross-shard project edges from the original full-expression references."""
import argparse, csv, hashlib, collections
from pathlib import Path

def digest(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def normalize(source, dest):
    assert __debug__ and source.resolve()!=dest.resolve()
    names=set(); modules=set(); summary=[]; header='record\tname\tkind\tmodule\tinternal\tlevelParams\ttypeHash\tvalueHash\ttypeDeps\tvalueDeps\tallTypeDeps\tallValueDeps'
    with source.open() as f:
        assert next(f).rstrip('\n')==header
        for line in f:
            if line.startswith('C\t'):
                x=line.rstrip('\n').split('\t'); assert len(x)==12 and x[1] not in names; names.add(x[1])
            elif line.startswith('M\t'):
                x=line.rstrip('\n').split('\t'); assert len(x)==12 and x[1]==x[3] and x[1] not in modules; modules.add(x[1])
            elif line.startswith('FULL PROJECT AXIOMS PASS:'):summary.append(line)
            else:raise ValueError(line[:200])
    assert len(summary)==1
    added=collections.Counter(); counts=collections.Counter(); owner_counts=collections.Counter()
    with source.open() as src,dest.open('w') as dst:
        for line in src:
            if line.startswith('C\t'):
                x=line.rstrip('\n').split('\t');assert x[3] in modules; owner_counts[x[3]]+=1
                for i,j,k in [(8,10,'T'),(9,11,'V')]:
                    old=x[i].split();all_refs=x[j].split();new=[n for n in all_refs if n in names]
                    assert set(old)<=set(new) and len(old)==len(set(old)) and len(new)==len(set(new)),(x[1],k)
                    added[k]+=len(new)-len(old);counts[k]+=len(new);x[i]=' '.join(new)
                dst.write('\t'.join(x)+'\n')
            else:dst.write(line)
    print('Modules',len(modules),'constants',len(names),'added cross-shard T/V',dict(added),'total direct project T/V',dict(counts))
    print('Raw SHA-256',digest(source));print('Normalized SHA-256',digest(dest))
    return dict(added)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('dest',type=Path);a=p.parse_args();normalize(a.source,a.dest)
