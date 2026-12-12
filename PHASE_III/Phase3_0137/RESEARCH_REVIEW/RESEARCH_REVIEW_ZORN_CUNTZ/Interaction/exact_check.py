from fractions import Fraction as Q


def check():
    count = 0
    for q in range(2, 65):
        rate = Q(q, (q + 1) ** 2)
        assert rate > Q(q + 1, (q + 2) ** 2)
        count += 1
        for t in (Q(0), Q(1, 3), Q(1, 2), Q(1), Q(2), Q(3)):
            # Here t is the dimensionless matched-step parameter k*lambda.
            a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            assert a*a+b*b == 1
            assert sum((b*b/q for _ in range(q)), Q(0)) == b*b
            count += 2
        a, b = Q(0), Q(1)
        assert a == 0 and b*b/q == Q(1, q)
        count += 1
        r = Q(1, q)
        for n in range(1, 12):
            ev = (1-r) * sum((r**(2*k) for k in range(n)), Q(0))
            od = r*ev
            assert ev == (1-r**(2*n))*Q(q, q+1)
            assert od == (1-r**(2*n))*Q(1, q+1)
            assert ev+od == 1-r**(2*n)
            # Finite root Haar energy geometric sum and omitted tail.
            assert sum(((1-r)*r**k for k in range(n)), Q(0)) == 1-r**n
            count += 4
    lam = Q(1, 8)
    c = 2*lam-1
    assert c == Q(-3, 4)
    assert c*c == Q(9, 16)
    assert c*c-1 == Q(-7, 16)
    assert (2*c*c-1)**2 == Q(1, 64)
    assert (c*c)**2-(2*c*c-1)**2 == Q(77, 256)
    print(f"{count+5} exact rational assertions passed")


if __name__ == "__main__":
    check()
