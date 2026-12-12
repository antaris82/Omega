from collections import Counter
from fractions import Fraction as Q

a, b = Q(3, 5), Q(4, 5)
axis = [(1, 0), (1, 0), (0, 1), (0, 1)]
coherent = [(a, b), (a, -b), (b, a), (b, -a)]
gain = Q(3033, 2048)

def moments(xs):
    return tuple(sum(f(x, y) for x, y in xs) / Q(len(xs))
                 for f in (lambda x,y:x*x, lambda x,y:x*y, lambda x,y:y*y))

assert moments(axis) == moments(coherent) == (Q(1, 2), 0, Q(1, 2))
for xs, count in ((axis, 4), (coherent, 8)):
    assert all(x*x+y*y == 1 for x, y in xs)
    records = [(gain*x*x, gain*y*y) for x, y in xs]
    assert tuple(sum(v)/4 for v in zip(*records)) == (gain/2, gain/2)
    assert sum(e != 0 for pair in records for e in pair) == count

bunched = [0]*9 + [1]*16
spaced = [0,1]*9 + [1]*7
for word, repeated in ((bunched,23), (spaced,7)):
    phases = [word[k:]+word[:k] for k in range(25)]
    for j in range(25):
        assert Counter(w[j] for w in phases) == {0: 9, 1: 16}
        assert sum(w[j] == w[(j+1)%25] for w in phases) == repeated
    assert Counter(map(tuple, [w[1:]+w[:1] for w in phases])) == Counter(map(tuple, phases))

print("Identical moments and mean energies, different record counts; stationary conditional schedules checked at every phase.")
