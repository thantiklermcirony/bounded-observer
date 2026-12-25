"""R190. Rational reconstruction from independent fixtures and interval enclosures."""
from fractions import Fraction as Q
from math import isqrt

if not __debug__:
    raise RuntimeError("Assertions required")

class I:
    def __init__(self,a,b=None):
        self.a,self.b=Q(a),Q(a if b is None else b)
        assert self.a<=self.b
    def __add__(self,o):
        o=cast(o)
        return I(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):
        return I(-self.b,-self.a)
    def __sub__(self,o):
        return self+-cast(o)
    def __rsub__(self,o):
        return -self+cast(o)
    def __mul__(self,o):
        o=cast(o)
        v=[x*y for x in (self.a,self.b) for y in (o.a,o.b)]
        return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=cast(o)
        assert o.a*o.b>0
        return self*I(1/o.b,1/o.a)
    def root(self):
        assert self.a>=0
        k=10**12
        return I(Q(isqrt(self.a*k*k//1),k),Q(isqrt(self.b*k*k//1)+1,k))
    def text(self):
        return '[%.8f, %.8f]' % (float(self.a),float(self.b))

def cast(o):
    return o if isinstance(o,I) else I(o)

def port(t,d):
    # Two fixed lossless contacts. First measure in normalized energy coordinates.
    gain,background=(Q(2),Q(1,3)) if d>0 else (Q(3,2),Q(-1,2))
    f=(d-t)/(t*t-1)
    z=gain*f+background
    return ((1-z*z)/(1+z*z),-2*z/(1+z*z))

def proots(d):
    b=Q(8,17)
    return (d-2*b,d+b/2,d-b/2,d+2*b)

def extract(roots):
    u,v,r,s=roots
    d=(u*v-r*s)/(u+v-r-s)
    return d,(d-u)*(v-d)

def join(port1,port2):
    d,b=port1
    e,c=port2
    T=d+e+(b-c)/(d-e)
    return T,(T-d)*d-b

def recover(T,P):
    center,scale=Q(25,8),Q(15,8)
    delta=(T*T-4*P).root()
    return [center+scale*(T+s*delta)/2 for s in (-1,1)]

rad=Q(1,1000)
margin=[]
exact=[]
boxes=[]
for d in (Q(15,17),Q(-15,17)):
    u,v,r,s=proots(d)
    assert port(u,d)==port(v,d) and port(r,d)==port(s,d)
    assert port(u,d)!=port(s,d)
    for t in (u,v,r,s):
        a,b=port(t,d)
        for sign in (-1,1):
            x,y=port(t+sign*rad,d)
            margin.append(-sign*(a*y-b*x))
    values=extract((u,v,r,s))
    assert values==(d,Q(64,289))
    exact.append(values)
    boxes.append(extract([I(t-rad,t+rad) for t in (u,v,r,s)]))
    print("Level pairs at",tuple(map(str,(u,v,r,s))),"recover",*[str(x) for x in values])
assert join(*exact)==(0,-1)
print("Endpoint imaginary sign margins at least %.8f"%float(min(margin)))
print("Reconstructed eigenvalue enclosures",*[i.text() for i in recover(*join(*boxes))])

assert min(margin)>Q(6,10000)
l,h=recover(*join(*boxes))
assert Q(1202,1000)<l.a<=Q(5,4)<=l.b<Q(1298,1000)
assert Q(4952,1000)<h.a<=5<=h.b<Q(5048,1000)

# Generic rational interpolation in ascending powers. Recover the monic
# denominator q and degree n-1 direction D without any fixture constants.
from pencil import line, cross, evaluate
for n in range(2,9):
    levels=[Q(j*j+3*j-7,5) for j in range(n)]
    sites=[Q(-17-j,3) for j in range(2*n+1)]
    lines=[]
    for port_id,(a,b,c,d) in enumerate(((3,-1,2,4),(-2,5,3,7))):
        weights=[Q((1+j)**(port_id+1)) for j in range(n)]
        ys=[]
        for t in sites:
            F=sum(w/(x-t) for w,x in zip(weights,levels))/sum(weights)
            ys.append((t,(a*F+b)/(c*F+d)))
        lines.append(line(ys,n))
    poly=cross(*lines)
    assert len(poly)==n+1 and poly[-1]==1
    assert all(evaluate(poly,t)==0 for t in levels)
    print("Recovered %d exact levels from two sets of %d fixed samples."%(n,len(sites)))
