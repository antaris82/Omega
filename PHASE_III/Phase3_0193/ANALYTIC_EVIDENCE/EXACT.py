from fractions import Fraction as Q
# A comparison map, not a derived dynamical law.
# q is the residual fraction; h is a chosen gain.
def step(a,b,q,h):
    E=a*a+b*b
    w=a*a/E
    k=h*(w-q)*a*b/E
    c=(1-k*k)/(1+k*k); d=2*k/(1+k*k)
    A=c*a+d*b; B=c*b-d*a
    v=A*A/E
    assert A*A+B*B==E
    assert c*c+d*d==1
    assert v-w==4*h*(w-q)*w*(1-w)*(1-k*k+h*(w-q)*(1-2*w))/(1+k*k)**2
    return A,B,w,v,k
count=0
for a0 in range(-5,6):
 for b0 in range(-5,6):
  if a0==b0==0: continue
  for j in range(13):
   q=Q(j,12)
   for h in (Q(1,4),Q(1,8),Q(1,16)):
    a,b,w,v,k=step(Q(a0),Q(b0),q,h)
    assert Q(0)<=v<=1 and abs(k)<=h/2
    assert a*a0>=0 and b*b0>=0
    if w==q or w in (0,1): assert v==w
    elif w>q:
     assert v>w and v-w>=2*h*(w-q)*w*(1-w)
    else:
     assert v<w and w-v>=2*h*(q-w)*w*(1-w)
    count+=1
print(f'PASS {count} exact Cayley-step cases; norm, sign, drift, separatrix and quantitative progress.')
# Pure axes and the separatrix are fixed, including exact rational tie.
a,b,w,v,k=step(Q(3,5),Q(4,5),Q(9,25),Q(1,4));assert (a,b,w,v,k)==(Q(3,5),Q(4,5),Q(9,25),Q(9,25),0)
# Conditional descent reverses the repulsive drift, a falsifying comparison.
for q in (Q(1,10),Q(1,2),Q(9,10)):
 a,b,w,v,k=step(Q(3,5),Q(4,5),q,-Q(1,4))
 assert abs(v-q)<abs(w-q)
print('PASS exact tie and opposite-orientation controls. No native dynamic law or residual measure asserted.')
