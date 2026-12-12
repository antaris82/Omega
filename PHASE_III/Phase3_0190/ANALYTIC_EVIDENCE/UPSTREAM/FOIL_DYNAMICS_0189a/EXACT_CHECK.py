from fractions import Fraction as F
n = 0
for j in range(1,20):
    l = F(j,20)
    g = l*(1-l)
    k = 1/l
    a = (1-k*k*g)/(1+k*k*g)
    b = 2*k/(1+k*k*g)
    assert a == 2*l-1 and b == 2
    for i in range(-4,5):
        for z in range(-4,5):
            x,y = F(i,3),F(z,5)
            X,Y = a*x+g*b*y,a*y-b*x
            assert X == (2*l-1)*x+2*g*y and Y == (2*l-1)*y-2*x
            assert X*X+g*Y*Y == x*x+g*y*y
            n += 1
print('PASS',n,'exact rational active-plane tests; 19 lambda values')
