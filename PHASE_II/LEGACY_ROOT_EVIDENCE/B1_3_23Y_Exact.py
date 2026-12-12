from fractions import Fraction as F
from itertools import combinations

N = 4

def response(selected):
    k = len(selected)
    return [[(F(1) if i == j else F(0)) - F(1, k)
             if i in selected and j in selected else F(0)
             for j in range(N)] for i in range(N)]

def check(old, new):
    after = tuple(sorted(old + (new,)))
    a, b = response(old), response(after)
    k = len(old)
    w = [(-F(1,k) if i in old else F(1) if i == new else F(0))
         for i in range(N)]
    rate = F(k,k+1)
    for i in range(N):
        for j in range(N):
            assert b[i][j] - a[i][j] == rate*w[i]*w[j], (old, new, i, j)
    return w,rate

count=0
for k in range(1,N):
    for old in combinations(range(N),k):
        for new in range(N):
            if new not in old:
                check(old,new)
                count+=1
print(f'Generic nonempty old selections: {count} births × 16 entries: PASS')
for k in (1,2,3):
    w,r=check(tuple(range(k)),k)
    print(f'S{k} -> S{k+1}: rate={r}, innovation={w}: PASS')
