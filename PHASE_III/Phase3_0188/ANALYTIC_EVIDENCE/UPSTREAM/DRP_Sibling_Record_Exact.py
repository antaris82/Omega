from fractions import Fraction as Q
a, b = Q(1, 18), Q(2, 3)
read = lambda a, b: Q(2, 3) * a - Q(1, 18) * b
for sign, expected in ((1, Q(0)), (-1, Q(4, 729))):
    assert read(a, sign*b)**2 == expected
    assert a*a+(sign*b)**2 == Q(145, 324)
    assert a*a+(sign*b)**2-read(a, sign*b)**2+expected == Q(145, 324)
assert Q(4, 729)/Q(145, 324) == Q(16, 1305)
print("7 exact scalar checks passed; no operator or kernel claims.")
