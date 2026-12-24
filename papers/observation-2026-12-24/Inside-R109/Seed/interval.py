"""Integer outward-rounded interval Taylor proof of the finite response.
No floating point arithmetic in the integration, domain or separation checks.
"""
from fractions import Fraction as F
from functools import reduce
from operator import mul

unit=1<<100
class Ball:
    def __init__(self,x,y):
        assert type(x)==type(y)==int and x<=y
        self.lo,self.hi=x,y
    def __neg__(self):return Ball(-self.hi,-self.lo)
    def __add__(self,b):
        b=asbox(b)
        return Ball(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __sub__(self,b):return self+-asbox(b)
    def __rsub__(self,b):return b+-self
    def __mul__(self,b):
        b=asbox(b)
        vals=[x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return Ball(min(vals)//unit,-((-max(vals))//unit))
    __rmul__=__mul__
    def __truediv__(self,n):
        assert type(n)==int and n>0
        return Ball(self.lo//n,-((-self.hi)//n))
    def inside(self,b):return b.lo<self.lo and self.hi<b.hi
    def show(self,p=9):
        l=self.lo*10**p//unit
        r=-((-self.hi*10**p)//unit)
        return f'[{l},{r}] / 10^{p}'
def asbox(x):
    if isinstance(x,Ball):return x
    v=F(x)*unit
    return Ball(v.numerator//v.denominator,-((-v.numerator)//v.denominator))
def multiply(a,b):
    return [sum((a[i]*b[j-i] for i in range(j+1)),asbox(0)) for j in range(len(a))]
def nextterm(y,k):
    # Normalized Taylor coefficient of a polynomial vector field
    n,U,p,v,s,c,H,T=y
    def m(*terms):return reduce(multiply,terms)[-1]
    return [-m(n,n),-m(U,p),-m(n,p)-(m(U,v,v)-m(U,s,s))/2,
            -m(n,v)+m(p,v)-m(s,c),m(c,v),-k*m(s,v),
            m(n,H)/2-3*(m(T,H,p,p)+m(T,H,U,v,v)+m(T,H,U,s,s))/2,
            asbox(1 if len(T)==1 else 0)]
def jets(state,k,order):
    z=[[x] for x in state]
    for j in range(1,order+1):
        d=nextterm(z,k)
        for x,h in zip(z,d):x.append(h/j)
    return z
def trial(k,steps,d):
    state=list(map(asbox,[F(1,4),F(1,4),0,F(1,2),0,1,1,4]))
    h=asbox(F(1,steps))
    span=Ball(0,h.hi)
    dr=Ball(-unit//16,unit//16)
    for j in range(steps):
        region=[x+dr for x in state]
        rate=nextterm([[x] for x in region],k)
        assert all((x+span*r).inside(y) for x,r,y in zip(state,rate,region))
        poly=jets(state,k,d-1)
        remainder=jets(region,k,d)
        state=[]
        for series,bound in zip(poly,remainder):
            val=bound[d]
            for t in reversed(series):val=h*val+t
            state.append(val)
    n,U,p,v,s,c,H,T=state
    assert n.lo*5<=unit<=n.hi*5 and T.lo<=5*unit<=T.hi
    assert (c*c+k*s*s).lo<=unit<=(c*c+k*s*s).hi
    return 3*U*s*s/2,3*H*U*s*s/2
for steps,d in [(32,8),(48,9)]:
    print("steps",steps,"order",d)
    for k in (-1,1):
        r,h=trial(k,steps,d)
        assert (h.lo*10000>432*unit if k==-1 else h.hi*10000<405*unit)
        assert (h.lo*1000>43*unit if k==-1 else h.hi*1000<41*unit)
        print("K",k,"Ric_xx",r.show(),"normalized",h.show())
print("Threshold 0.042 with absolute error 0.001 passed")
