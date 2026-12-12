from fractions import Fraction as Q
c = -Q(3, 4)
g = 2 * (c**2 + c**6)
assert g == Q(3033, 2048)
e = lambda a, b: (g*a*a, g*b*b)
assert e(Q(1), Q(0)) == (g, 0)
mix = e(Q(3, 5), Q(4, 5))
assert sum(mix) == g and 0 < min(mix) <= max(mix) < g
assert mix == (Q(9, 25)*g, Q(16, 25)*g)
assert e(Q(1), Q(1)) == (g, g)
assert all(x+y != 2*g for x in (Q(0), 5*g) for y in (Q(0), 5*g))
print("Explicit gain, equal-energy counterexample, symmetry and four sharp-recoding cases checked.")
