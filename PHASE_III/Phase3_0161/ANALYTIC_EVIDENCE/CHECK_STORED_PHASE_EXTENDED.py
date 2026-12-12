from fractions import Fraction as F
import EXACT_HORIZON as m
for age in range(3):
    w=(0,)*(3+2*age); left=w+(1,); conv=m.converter(w)
    for suffix in [(1,0),(1,1),(0,0)]+[(1,)+(0,)*k for k in range(3,8)]:
        cut=w+suffix; trie=m.prefix_set([left,w,cut]+[a for a,_ in conv])
        l=m.Field(trie,left); r=m.build(trie,(w,conv))
        a=m.Field(trie,left); b=m.build(trie,(w,conv))
        a.apply(cut,4,True); b.apply(cut,4,True)
        aa,ab,ba,bb=l.dot(a),l.dot(b),r.dot(a),r.dot(b)
        assert ab==ba and a.dot(a)==b.dot(b)==1 and a.dot(b)==0
        if len(suffix)>=4:
            k=len(suffix)-1; s=F(1,6)*F(1,4)**(k-1)
            assert (aa,ab,bb)==(-1+2*s,-F(9,4)*s,-1+F(81,32)*s)
        if age==0:
            print('cut',suffix,'compression',aa,ab,bb,'outside two-line span',1-aa*aa-ab*ab,1-bb*bb-ab*ab,'contrast',2*aa*ab,flush=True)
print('PASS: 24 exact age/cut matrices, 15 deep rank-one formula checks.',flush=True)
for n in range(1,6):
    items=[m.prec(True,k,-2*k) for k in [1,n]]
    orig=(0,)*(2*n)
    trie=m.prefix_set([s for s,_ in items]+[a for _,ops in items for a,_ in ops]+[orig+(0,),orig+(1,)])
    f,g=[m.build(trie,x) for x in items]
    assert f.inc==g.inc and all(f.tails[w].out==g.tails[w].out for w in f.tails)
    assert g.dot(g)==1
    assert all(not c or m.cone((0,0,1),4,w) for w,c in g.inc.items())
    assert all(not v.out or m.cone((0,0,1),4,w) for w,v in g.tails.items())
    if n>=2:
        for b in (0,1):
            h=m.build(trie,items[1]);h.apply(orig+(b,),2)
            assert h.dot(h)==0
    print('right delay',n,'whole translated profile equal; side-cone support; unit norm; original cuts dark' if n>=2 else 'whole profile equal; side-cone support; unit norm',flush=True)
print('PASS: five whole-profile checks; finite comparison evidence only.',flush=True)
