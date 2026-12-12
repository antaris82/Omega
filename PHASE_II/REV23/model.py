import sympy as sp
z=sp.symbols('z0:8'); w=sp.symbols('w0:8'); t,s,lam,mu=sp.symbols('t s lam mu')
def dot3(p1,p2,p3,q1,q2,q3): return p1*q1+p2*q2+p3*q3
def crs(p2,p3,q2,q3): return p2*q3-p3*q2
def zmulS(L,M,Z,W):
  a,x1,x2,x3,l1,l2,l3,d=Z; A,X1,X2,X3,L1,L2,L3,D=W
  return [a*A+dot3(L1,L2,L3,x1,x2,x3),
    a*X1+D*x1-M*crs(l2,l3,L2,L3), a*X2+D*x2-M*crs(l3,l1,L3,L1), a*X3+D*x3-M*crs(l1,l2,L1,L2),
    A*l1+d*L1+L*crs(x2,x3,X2,X3), A*l2+d*L2+L*crs(x3,x1,X3,X1), A*l3+d*L3+L*crs(x1,x2,X1,X2),
    d*D+dot3(l1,l2,l3,X1,X2,X3)]
def diag(Z): a,x1,x2,x3,l1,l2,l3,d=Z; return [a,t*x1,x2,x3,s*l1,l2,l3,d]
lhs=diag(zmulS(lam,mu,z,w)); rhs=zmulS(lam*s,mu*t,diag(z),diag(w))
R=[]
for i in range(8):
  D=sp.expand(lhs[i]-rhs[i])
  q,r=sp.div(D, t*s-1, t,s)  # polynomial division in t,s
  assert sp.expand(r)==0, (i,r)
  q=sp.expand(q); assert sp.expand(q*(t*s-1)-D)==0
  R.append(q)
# norm remainder
def normG(Z): a,x1,x2,x3,l1,l2,l3,d=Z; return a*d-dot3(l1,l2,l3,x1,x2,x3)
Dn=sp.expand(normG(diag(z))-normG(z)); qn,rn=sp.div(Dn,t*s-1,t,s); assert rn==0
names={**{z[i]:f'(sZ.{f})' for i,f in enumerate(['a','x1','x2','x3','l1','l2','l3','d'])},
       **{w[i]:f'(sW.{f})' for i,f in enumerate(['a','x1','x2','x3','l1','l2','l3','d'])},
       t:'pT',s:'pS',lam:'pL',mu:'pM'}
def pe(poly):
  poly=sp.Poly(poly,*(list(z)+list(w)+[t,s,lam,mu]))
  terms=[]
  for mon,c in poly.terms():
    fac=[]
    for v,e in zip(poly.gens,mon): fac+= [names[v]]*e
    m=' * '.join(fac) if fac else 'PE.one'
    c=int(c)
    if c==0: continue
    base=f'({m})'
    term=' + '.join([base]*abs(c)) if abs(c)>1 else base
    if abs(c)>1: term=f'({term})'
    terms.append(f'-{term}' if c<0 else term)
  return ' + '.join(terms) if terms else 'PE.zero'
print('R=',[str(x) for x in R]); print('normrem',qn)

assert sp.expand(qn*(t*s-1)-Dn)==0
print("PASS B35.1: 8 transport remainders and norm remainder")
