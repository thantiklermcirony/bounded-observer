"""Exact rational bounds for all positive pulses on a finite tilted universe."""
from fractions import Fraction as F
from math import isqrt

class I:
    def __init__(self,a,b=None):
        self.l=F(a)
        self.r=F(b) if b is not None else self.l
        assert self.l<=self.r
    def __repr__(self):return '[%.11f, %.11f]'%(self.l,self.r)
    def __add__(x,y):
        y=box(y)
        return I(x.l+y.l,x.r+y.r)
    __radd__=__add__
    def __neg__(x):return I(-x.r,-x.l)
    def __sub__(x,y):return x+(-box(y))
    def __rsub__(x,y):return box(y)+(-x)
    def __mul__(x,y):
        y=box(y)
        a=[p*q for p in (x.l,x.r) for q in (y.l,y.r)]
        return I(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=box(y)
        assert y.l>0
        return x*I(1/y.r,1/y.l)
    def __rtruediv__(x,y):return box(y)/x
    def magnitude(x):return max(abs(x.l),abs(x.r))
    def sqrt(x):
        def floor(p):return isqrt(p.numerator*10**36//p.denominator)
        assert x.l>=0
        return I(F(floor(x.l),10**18),F(floor(x.r)+1,10**18))
def box(x):return x if isinstance(x,I) else I(x)
def bounds(T,g,detail=False):
    # A denotes material area. The tilted area starts at three.
    A,Q,D=I(1,'1.01'),I(2,'2.01'),I('.99','1.01')
    def flow(A,Q,D):
        k=(2*D+1/A)/Q-Q/(2*A)
        return Q,2*D,D*k
    dt=I(0,T)
    At,Qt,Dt=flow(A,Q,D)
    a,q,d=1+dt*At,2+dt*Qt,1+dt*Dt
    assert a.r<A.r and q.r<Q.r and d.l>D.l and d.r<D.r
    assert At.l>0 and Qt.l>0
    if detail:print('Initial derivative enclosure',At,Qt,Dt)
    A,Q,D=a,q,d
    At,Qt,Dt=flow(A,Q,D)
    k=Dt/D
    kt=(2*Dt-Q/(A*A))/Q-(2*D+1/A)*Qt/(Q*Q)-Qt/(2*A)+Q*Q/(2*A*A)
    Dtt=Dt*k+D*kt
    B,Bt,Btt=(1+A)/2,Q/2,Qt/2
    C,Ct,Ctt=B+8*g*D,Bt+8*g*Dt,Btt+8*g*Dtt
    P,Pt,Ptt=B*C,Bt*C+B*Ct,Btt*C+2*Bt*Ct+B*Ctt
    r2=C/B
    rate=(Ct/C-Bt/B)/2
    U=(Ptt/(4*P)-3*Pt*Pt/(16*P*P)-Pt/(4*P)*rate)/r2
    q=U.magnitude()*T**2*r2.r/4
    assert q<F(1,100) and r2.l>1
    margin=q/(1-q)
    signal=I(1-margin,1+margin)/(2*P.sqrt())
    if detail:
        print('Material area, expansion Q, lapse D',A,Q,D)
        print('Stiffness',g,'potential bound',U,'kernel error <= %.5e'%margin)
    return signal
if __name__=='__main__':
    for t in [F(1,1000),F(1,2000),F(1,4000)]:
        sat=bounds(t,F(1,2),t==F(1,1000))
        sub=bounds(t,F(3,8),t==F(1,1000))
        assert sat.r<sub.l
        print('t <=',t,'contact',sat,'alternative',sub,'gap %.10f'%(sub.l-sat.r))
        assert sat.l>F('0.2233') and sat.r<F('0.2237')
        assert sub.l>F('0.2496') and sub.r<F('0.2501')
    for i in range(1,17):
        T=F(1,1000*2**(i-1))
        for g in [F(3,8),F(1,2)]:
            calc=bounds(T,g)
            assert calc.l**2*4*(1+8*g)<=1<=calc.r**2*4*(1+8*g)
    print("32 short-window enclosures contain their local point limit.")
