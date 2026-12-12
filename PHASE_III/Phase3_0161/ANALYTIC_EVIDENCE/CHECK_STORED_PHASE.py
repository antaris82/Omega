from fractions import Fraction as F
import EXACT_HORIZON as model

def test(age, suffix):
    w = (0,) * (3+2*age)
    left = w + (1,)
    cut = w + suffix
    conv = model.converter(w)
    trie = model.prefix_set([left,w,cut] + [a for a,_ in conv])
    l = model.Field(trie,left)
    r = model.build(trie,(w,conv))
    assert (l.dot(l),r.dot(r),l.dot(r)) == (1,1,0)
    lw = model.Field(trie,left)
    rw = model.build(trie,(w,conv))
    lw.apply(cut,4,True)
    rw.apply(cut,4,True)
    d, x = l.dot(lw), l.dot(rw)
    return d,x,(d+x)**2/2,(d-x)**2/2,2*d*x

cases = [
    ((1,0), (F(-2,3),F(-7,24),F(529,1152),F(9,128),F(7,18))),
    ((1,0,0,0), (F(-47,48),F(-3,128),F(148225,294912),F(134689,294912),F(47,1024))),
    ((1,1), (F(-2,3),F(7,24),F(9,128),F(529,1152),F(-7,18))),
    ((0,0), (F(-1),F(0),F(1,2),F(1,2),F(0))),
]
for age in range(5):
    for suffix,expected in cases:
        got = test(age,suffix)
        assert got == expected, (age,suffix,got)
        print(age,suffix,*(str(x) for x in got))
old_haar = model.haar

def reversed_haar(anchor, address):
    return -old_haar(anchor,address)

model.haar = reversed_haar
for suffix,expected in cases:
    assert test(0,suffix) == expected
print("PASS: common sign reversal; 20 age/cut checks.")
