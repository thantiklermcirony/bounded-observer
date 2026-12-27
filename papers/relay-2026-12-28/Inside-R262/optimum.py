"""Outward rounded integer intervals for the unique limiting transfer optimum."""
from math import isqrt
from fractions import Fraction
S=10**45
class I:
    def __init__(self,a,b=None):
        if b is None:
            x=Fraction(a)*S
            self.l=x.numerator//x.denominator
            self.r=-((-x.numerator)//x.denominator)
        else:self.l,self.r=a,b
        assert self.l<=self.r
    def __add__(self,z):
        z=box(z)
        return I(self.l+z.l,self.r+z.r)
    __radd__=__add__
    def __neg__(self):return I(-self.r,-self.l)
    def __sub__(self,z):return self+-box(z)
    def __rsub__(self,z):return box(z)+-self
    def __mul__(self,z):
        z=box(z)
        p=(self.l*z.l,self.l*z.r,self.r*z.l,self.r*z.r)
        return I(min(p)//S,-((-max(p))//S))
    __rmul__=__mul__
    def __truediv__(self,z):
        z=box(z)
        assert z.l>0
        return self*I(S*S//z.r,-((-S*S)//z.l))
    def __rtruediv__(self,z):return box(z)/self
    def root(self):
        assert self.l>0
        return I(isqrt(self.l*S),isqrt(self.r*S)+1)
    def covers(self,x):return self.l<=Fraction(x)*S<=self.r
    def printed(self,d=20):
        m=S//10**d
        def txt(k):
            a,b=divmod(abs(k),10**d)
            return ('-' if k<0 else '')+str(a)+'.'+str(b).zfill(d)
        return '['+txt(self.l//m)+', '+txt(-((-self.r)//m))+']'
def box(a):return a if isinstance(a,I) else I(a)

def atan(x):
    assert 0<=x.l<=x.r<S//2
    u=x
    result=I(0)
    for j in range(72):
        result+=u/(2*j+1)
        u=-u*x*x
    # The next term bounds the remainder of the alternating series.
    return I(result.l,(result+u/145).r)

pi=16*atan(I(1)/5)-4*atan(I(1)/239)
def evaluate(c):
    D=(4*c*c-1).root()
    s=(1-c*c).root()
    a=pi/2-atan(s/D)
    b=pi/2-atan(2*s/D)
    g=(4-2/c+1/(c*c))*b-3*a+(1-c)*(3*c-1)*D/(c*c*s)
    p=((4*c-1)*b-c*(c+2)*a+s*D)/(pi*c*(1-c))
    return g,p

if __name__=='__main__':
    assert pi.l>I('3.1415926535897932384626433832795028841971').r
    assert pi.r<I('3.1415926535897932384626433832795028841972').l
    l=I('0.9388953394856785765433037')
    r=I('0.9388953394856785765433039')
    assert evaluate(l)[0].l>0 and evaluate(r)[0].r<0
    region=I(l.l,r.r)
    p=evaluate(region)[1]
    assert p.l>I('0.01873080164500561891').r
    assert p.r<I('0.01873080164500561892').l
    print('Directed interval arithmetic, 45 decimal places internally.')
    print('Unique optimizer',region.printed(25))
    print('Derivative numerator at left ',evaluate(l)[0].printed(30))
    print('Derivative numerator at right',evaluate(r)[0].printed(30))
    print('Optimal limiting transfer',p.printed())
    print('Proof of uniqueness is in Optimum.md.')
