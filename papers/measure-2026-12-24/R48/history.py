"""Exact certificate for the two matched classical histories in Current.md."""
from fractions import Fraction as Q
from math import comb,log,cos
if not __debug__:
    raise RuntimeError('Run with assertions enabled')


class Poly(tuple):
    # Coefficients in increasing powers of z.
    def __new__(cls,*args):
        return super().__new__(cls,map(Q,args))
    def __add__(self,b):
        b=poly(b)
        return Poly(*(self.at(i)+b.at(i) for i in range(max(len(self),len(b)))))
    __radd__=__add__
    def __neg__(self):
        return Poly(*(-a for a in self))
    def __sub__(self,b):
        return self+-poly(b)
    def __rsub__(self,b):
        return -self+b
    def at(self,i):
        return self[i] if 0<=i<len(self) else Q(0)
    def __mul__(self,b):
        b=poly(b)
        coeff=[Q(0)]*(len(b)+len(self)-1)
        for i,a in enumerate(self):
            for j,c in enumerate(b):
                coeff[i+j]+=a*c
        return Poly(*coeff)
    __rmul__=__mul__
    def __pow__(self,n):
        v=Poly(1)
        for _ in range(n):
            v=v*self
        return v
    def diff(self):
        return Poly(*(i*self[i] for i in range(1,len(self))))
    def integ(self):
        return sum(c*(1-Q(1,2)**(i+1))/(i+1) for i,c in enumerate(self))
    def ev(self,z):
        return sum(c*z**i for i,c in enumerate(self))
    def positive(self):
        # Bernstein coefficients on the unit interval after z = (1+s)/2.
        n=len(self)-1
        c=self.ev(Poly(Q(1,2),Q(1,2)))
        lo=min(sum(c.at(i)*comb(k,i)/comb(n,i) for i in range(k+1)) for k in range(n+1))
        assert lo>0, float(lo)
        return lo


def poly(a):
    return a if isinstance(a,Poly) else Poly(a)


z=Poly(0,1)
t=4*z-3
g=t*(1-t*t)**2
eps=Q(1,4000)
assert g.integ()==0 and (z*g).integ()==Q(1,105)
print("Exact equal proper time. Phase separation",8*eps/105)
for sign in [-1,1]:
    u=1+2*sign*eps*(1+z)*z*g
    for v in [Q(1,2),Q(1)]:
        assert u.ev(v)==1 and u.diff().ev(v)==0
    # G = A/u², G' = B/u³, G'' = C/u⁴
    A=(1+z)**2*(4-u*u)
    B=A.diff()*u-2*A*u.diff()
    C=B.diff()*u-3*B*u.diff()
    for p in (u,A,B,2*A*u-z*B,C,B*u-z*C):
        p.positive()
    print("Positive density, dominant energy and 0 < dp/drho < 1 verified for sign",sign)
    shift=float(4*eps/105)*sign
    print("Final phase offset %+.10f, P(-X) after continuation %.12f" %
          (shift,(1-cos(2*log(2)+shift))/2))
