from fractions import Fraction as Q

angle = Q(1, 8)
c = 2 * angle - 1
qz = (1 - angle) * angle
d = 2 * qz
assert (c, qz, d) == (Q(-3, 4), Q(7, 64), Q(7, 32))
alpha, beta, k = Q(1, 8), Q(3, 16), 28
gamma = alpha * alpha - k * beta * beta
assert -3 * gamma + 4 * alpha * beta == 3
assert -3 * (-4 * k * alpha * beta) + 4 * gamma == 4

def energy(a, b):
    return a*a + 7*b*b

def contrast(a, b):
    return a*a - 7*b*b

def fourth(a, b):
    return 2*contrast(a, b)**2 - energy(a, b)**2

def boundary(a, b):
    return -3*fourth(a, b) + 4*contrast(a, b)*a*b

def step(a, b):
    return (-3*a+7*b)/4, (-a-3*b)/4

checks = 0
for a0 in range(-4, 5):
    for b0 in range(-4, 5):
        if not (a0 or b0):
            continue
        a, b = Q(a0), Q(b0)
        E = energy(a, b)
        H = boundary(a, b)
        running = Q(0)
        for n in range(1, 81):
            A, B = step(a,b)
            assert A == c*a+d*(8*b)
            assert 8*B == -2*a+c*(8*b)
            assert energy(A,B) == E
            assert fourth(a,b) == contrast(a,b)**2-28*(a*b)**2
            assert boundary(A,B) - boundary(a,b) == 6*fourth(a,b)
            running += (a*a/E-Q(1,2))**2
            assert running/n == Q(1,8)+(boundary(A,B)-H)/(48*n*E*E)
            assert abs(running/n-Q(1,8)) <= Q(1,6*n)
            a,b = A,B
            checks += 1
print(f'PASS: {checks} exact rational steps and prefix checks across 80 nonzero seeds')
