"""Four separate probe launches, two pointers and the R475 ring writer.
Rational interval arithmetic after the integer Chebyshev enclosures in gate.py.
"""
from gate import trace,U
from fractions import Fraction as F
from math import isqrt


class I:
    def __init__(self,a,b=None):
        self.a=F(a)
        self.b=self.a if b is None else F(b)
        assert self.a<=self.b

    def __add__(self,y):
        return I(self.a+y.a,self.b+y.b)

    def __neg__(self):
        return I(-self.b,-self.a)

    def __mul__(self,y):
        if not isinstance(y,I):
            y=I(y)
        v=[u*w for u in (self.a,self.b) for w in (y.a,y.b)]
        return I(min(v),max(v))

    def root(self):
        assert self.a>=0
        den=1<<112
        def floor(x):
            return isqrt((x*den**2).numerator//(x*den**2).denominator)
        return I(F(floor(self.a),den),F(1+floor(self.b),den))


class Z:
    def __init__(self,a,b):
        self.x,self.y=a,b

    def __neg__(self):
        return Z(-self.x,-self.y)

    def __add__(self,z):
        return Z(self.x+z.x,self.y+z.y)

    def __mul__(self,z):
        if not isinstance(z,Z):
            return Z(self.x*z,self.y*z)
        return Z(self.x*z.x+-(self.y*z.y),self.x*z.y+self.y*z.x)

    def sq(self):
        return self*self

    def mod(self):
        def square(x):
            y=x*x
            return I(max(0,y.a),y.b)
        return (square(self.x)+square(self.y)).root()


def amp(m,t):
    # Projection onto the launch route in each flip sector.
    def c(j):
        return I(*trace(m,j))*F(1,U)
    x=F(4+m,8)
    a=c(t)
    b=(c(t-1)+-(a*x))*(1/(1-x*x))
    return Z(a,b*F(m-4,8))


def bounds(t):
    a,b,c,d=(amp(m,t) for m in range(4))
    p=(a+d)*F(1,2)
    q=(b+c)*F(1,2)
    u=(q+p)*F(1,2)
    v=(q+-p)*F(1,2)
    good=(q.sq().sq()+u.sq().sq()+v.sq().sq())*F(1,2)
    small=(u*v).sq().mod().b
    plus,minus=F(99877666,10**8),F(99801183,10**8)
    lp=good.mod().a*I(plus).root().a-small-(u*q).sq().mod().b*I(1-plus).root().b
    lm=(q*v).sq().mod().a*I(minus).root().a-small*(1+I(1-minus).root().b)
    return max(F(0),lp)**2,max(F(0),lm)**2


if __name__=='__main__':
    print("duration    total serial ticks     plus and minus lower bounds / 10^9")
    for t in (765,16896,24816,36260,36261,36262,158124,1782816,5154063,4488951669):
        a,b=bounds(t)
        assert 0<=a<=1 and 0<=b<=1
        print("%10d   %14d       %9d %9d"%(t,4*t+16384,int(a*10**9),int(b*10**9)))
        if t==36261:
            assert min(a,b)>F(975,1000)
        if t==5154063:
            assert min(a,b)>F(995,1000)
