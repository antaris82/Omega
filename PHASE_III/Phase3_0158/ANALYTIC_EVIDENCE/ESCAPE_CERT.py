from EXACT_HORIZON import F, Z, A, flatten, prefix_set, build, Field

PROBES=[(1,(0,0,0)),(1,(0,0,1)),(1,(0,0,0,0)),(2,(0,0,0,0))]
STARTS=[(0,),(1,),(0,0),(0,1)]
SCALE=6377292
NUM=[[-616896,1709424,-447120,2161728],
     [1329696,2239488,-524880,761076],
     [1443420,131220,4408992,-1574640],
     [-883319,209774,-70230,-1799952]]

def determinant(a):
    if not a: return 1
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in a[1:]]) for j,x in enumerate(a[0]))

def run():
    inp={t:[flatten(A*t,0,w) for w in STARTS] for t in (1,2)}
    roots=[w for _,w in PROBES]
    for v in inp.values():
        roots.extend(s for s,_ in v)
        roots.extend(a for _,ops in v for a,_ in ops)
    trie=prefix_set(roots)
    fields={t:[build(trie,w) for w in inp[t]] for t in inp}
    for (t,w),expected in zip(PROBES,NUM):
        p=Field(trie,w)
        row=[p.dot(x) for x in fields[t]]
        assert row==[F(m,SCALE) for m in expected], (t,w,row)
        print("escape row",t,w,row)
    assert F(determinant(NUM),SCALE**4)==F(1191685,43046721)
    a=[[25*sum(u*v for u,v in zip(c,d))-(SCALE*SCALE if i==j else 0)
        for j,d in enumerate(zip(*NUM))] for i,c in enumerate(zip(*NUM))]
    minors=[determinant([r[:n] for r in a[:n]]) for n in range(1,5)]
    assert all(v>0 for v in minors)
    print("scaled leading minors",minors)

if __name__=="__main__":
    run()
