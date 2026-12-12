from fractions import Fraction as Q
checks=0
def check(x):
    global checks
    assert x
    checks+=1
for p in range(2,10):
    for k in range(0,7):
        N=sum((Q(1,p)**(2*i) for i in range(k)),Q(0))
        A=N*Q(p-1,p*p)
        C=A*(p-1)
        def lam(q): return N*Q((p-1)*(q-p),p*p*(q-1))
        def B(q): return N*C/(q-1)
        check(A==Q(1,p+1)*(1-Q(1,p)**(2*k)))
        check(lam(p)==0)
        for q in range(p,p+13):
            check(N*lam(q)+B(q)==N*A)
            check(B(q)>=0)
            check((B(q)>0)==(k>0))
            check(N*(lam(q+1)-lam(q))==N*C/Q((q-1)*q))
            check((B(q)-B(q+1)>0)==(k>0))
            for r in range(q,q+8):
                check(N*(lam(r)-lam(q))==B(q)-B(r))
                check(0<=B(q)-B(r)<=B(q))
            for t in range(8):
                eps=Q(1,2**t)
                ceil=-(-(N*C/eps).numerator//(N*C/eps).denominator)
                r=max(q,p+ceil)
                check(B(r)<=eps)
                check(B(q)<=N*(lam(r)-lam(q))+eps)
        # independent telescoping finite energy plus exact remainder
        increments=[N*(lam(q+1)-lam(q)) for q in range(p,p+25)]
        check(sum(increments,Q(0))+B(p+25)==N*A)
print(f'PASS {checks} exact rational assertions; scalar identities only, not a Lean or Omega kernel test')
