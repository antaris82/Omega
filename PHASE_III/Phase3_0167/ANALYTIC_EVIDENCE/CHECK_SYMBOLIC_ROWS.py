import sympy as S
p,q=S.symbols('p q',integer=True,positive=True); G=S.symbols('G',positive=True)
a=lambda p:1-1/p
# local stage evaluations: support x2,y3 (root or radial); c represented by cases 0,1,2,other,new
# use symbolic p >=4 for interior. max(p,arity)=p for p>=3, so a_p*g=1.
def data(t, c, mode):
 if t==0:return (0,0,0,0)
 # input coefficients
 if mode=='root':vx=[S.Rational(1,2),-S.Rational(1,2),0];vy=[1,-1,0]; sx=sy=0
 else:vx=[S.Rational(1,2),S.Rational(1,2),0];vy=[S.Rational(1,3)]*3;sx=1;sy=1
 xc=vx[c] if c<3 else 0;yc=vy[c] if c<3 else 0
 if t==2:
  if c>=2:return (0,0,0,0)
  sy=sum(vy[:2]);return a(S.Integer(2))**2,xc-S.Rational(sx,2),S.Rational(3,4)*(yc-sy/2),a(S.Integer(2))**2*G
 return a(t)**2,xc-sx/t,yc-sy/t,a(t)**2*G
# correct for q>=4. difference f. norm of overlap F_t,F_old = norm old² for old labels. new stage otherwise.
def row(t,old,c,mode):
 # old/new inactive indicated 0. for diagonal new=0
 n,fx,fy,fr=data(t,c,mode);o,gx,gy,gr=data(old,c,mode)
 norm=n-o if t!=0 else o
 fx-=gx;fy-=gy;fr-=gr
 if mode=='root':rx=G*([S.Rational(1,2),-S.Rational(1,2),0][c] if c<3 else 0);ry=2*rx
 else:rx=G*(S.Rational(1,2) if c<2 else 0);ry=G*(S.Rational(1,3) if c<3 else 0)
 xy=norm*rx*ry+G*fx*fy-fr*(rx*fy+ry*fx)
 xx=norm*rx*rx+G*fx*fx-2*fr*rx*fx
 return S.factor(xy-S.Rational(3,2)*xx if mode=='root' else S.Rational(3,2)*(xy-xx))
def addrow(t,old,c):return row(t,old,c,'root')+row(t,old,c,'radial')
for t in (2,3):
 val=sum(addrow(S.Integer(t),S.Integer(t-1) if c<t-1 and t>2 else 0,c) for c in range(t)); expected={2:-G**2/16,3:G*(13*G-36)/144}[t]; assert S.simplify(val-expected)==0; print(t,S.factor(val))
val=sum(addrow(p,p-1,c) for c in range(3))+(p-4)*addrow(p,p-1,3)+addrow(p,0,3)
assert S.simplify(val)==0; print('p>=4',S.factor(val),S.apart(val,p))
# diagonal q>=4, all q-1 children
val=sum(addrow(0,q-1,c) for c in range(3))+(q-4)*addrow(0,q-1,3)
assert S.simplify(val)==0; print('diagonal',S.factor(val),S.apart(val,q))
print('PASS: symbolic cancellation of all parent rows for arbitrary q >= 4.')
