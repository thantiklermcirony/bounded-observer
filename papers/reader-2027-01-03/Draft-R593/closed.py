"""Validated homogeneous Einstein + massive streams. All enclosures use integers."""
from math import isqrt
from fractions import Fraction as Q
from itertools import combinations
import numpy as np
from elastic import B,P
from tidal import forms

U=10**16
class I:
    __slots__=('a','b')
    def __init__(self,a,b=None):
        if b is None:
            v=Q(a)*U
            a,b=v//1,-((-v)//1)
        self.a,self.b=int(a),int(b)
        assert self.a<=self.b
    def __add__(x,y):
        if not isinstance(y,I):y=I(y)
        return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return I(-x.b,-x.a)
    def __sub__(x,y):return x+-y
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if not isinstance(y,I):y=I(y)
        z=(x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b)
        return I(min(z)//U,-((-max(z))//U))
    __rmul__=__mul__
    def __repr__(x):
        return '['+str(x.a)+','+str(x.b)+']'
    def within(x,y):
        return y.a<x.a and x.b<y.b
    def sqrt(x):
        assert x.a>0
        return I(isqrt(x.a*U),isqrt(x.b*U)+1)

def split(x):
    return x[0:9].reshape((3,3)),x[9:18].reshape((3,3)),x[18:27].reshape((3,3)),x[27:-1],x[-1]
def join(h,b,l,u,d):
    return np.concatenate([h.ravel(),b.ravel(),l.ravel(),u.ravel(),[d]])
def conv(x,y,n,op):
    return sum(op(x[k],y[n-k]) for k in range(n+1))
def rhs(xs,inputs):
    p,weight=inputs
    # Coefficient of degree n in the polynomial vector field at a Taylor series.
    n=len(xs)-1
    h,b,l,u,d=zip(*(split(x) for x in xs))
    def mm(x,y):return x@y
    def times(x,y):return x*y
    theta=[a.trace() for a in b]
    bh=conv(h,b,n,mm)
    bl=[conv(b,l,m,mm) for m in range(n+1)]
    du=[conv(u,d,m,times) for m in range(n+1)]
    q=[(p.T*(a*weight))@p for a in du]
    supply=conv(l,q,n,mm)+np.eye(3,dtype=int).astype(object)*(du[n][:-1].sum()*I(Q(1,2)))
    db=supply*I(Q(1,3))-conv(b,theta,n,times)
    w=[((p@a)*p).sum(axis=1) for a in bl]
    u2=[conv(u,u,m,times) for m in range(n+1)]
    u3=[conv(u,u2,m,times) for m in range(n+1)]
    return join(bh*2,db,bl[n]*(-2),conv(u3,w,n,times),-conv(theta,d,n,times))
def taylor(y,p,n):
    a=[y]
    for k in range(n):a.append(rhs(a,p)*I(Q(1,k+1)))
    return a
def enclose(y,p,dt,order):
    # A priori enclosure by a strict first-exit test.
    box=y+I(-8*U,8*U)*dt
    reach=y+rhs([box],p)*I(0,dt.b)
    assert all(r.within(z) for r,z in zip(reach,box))
    # Taylor expansion through order-1 and interval remainder at intermediate times.
    a=taylor(y,p,order-1)
    v=taylor(box,p,order)[order]
    for c in a[::-1]:v=c+v*dt
    return v
def evolve(j,beam,steps=16,order=4,direction=(4,2,1),report=False):
    # Unit comoving density per stream, plus the resting controller.
    packet=[P[k] for k in B[j]+(6,)]
    assert tuple(map(sum,zip(*packet)))==(9,0,0,0)
    p=np.array([k[1:] for k in packet],dtype=object)
    r=np.array([[I(int(a==b)) for a in range(3)] for b in range(3)])
    H=I(1+Q(beam,9)).sqrt()
    y=join(r,r*H,r,np.array([I(Q(1,k[0])) for k in packet]+[I(1)]),I(1))
    v=np.array(direction,dtype=object)
    norm2=int(v@v)
    e=v*I(Q(1,norm2)).sqrt()
    raw=np.vstack([p,e])
    p=(raw,np.array([1]*5+[beam],dtype=object))
    a=taylor(y,p,2)
    expected=I(Q(1,2)+Q(forms(v)[j],18*norm2)+Q(2*beam,9))
    check=v@split(a[2])[0]@v-expected*norm2
    assert check.a<=0<=check.b
    dt=I(Q(1,8*steps))
    for _ in range(steps):y=enclose(y,p,dt,order)
    h,b,l,u,d=split(y)
    # Check inverse and constraint intervals as independent guards.
    for a in (h-h.T,l-l.T,h@l-np.eye(3,dtype=int).astype(object)):
        assert all(t.a<=0<=t.b for t in a.ravel())
    for i in range(3):
        assert h[i,i].a>sum(max(abs(h[i,k].a),abs(h[i,k].b)) for k in range(3) if k!=i)
    rho=d*(sum(x*(I(1)+v0@l@v0) for x,v0 in zip(u[:-1],raw[:-1]))+beam*u[-1]*(e@l@e))
    c=b.trace()*b.trace()-(b@b).trace()-rho*I(Q(2,3))
    assert c.a<=0<=c.b
    omega=(v@l@v*I(Q(1,norm2))).sqrt()
    assert (omega*u[-1]).a<=U<=(omega*u[-1]).b
    if report:return h,l,omega
    return (v@h@v*I(Q(1,norm2))).sqrt(),omega
def main():
    print('Outward endpoints divided by',U,'at time 1/8')
    bank=[]
    for beam in (0,1):
        print('Probe energy',beam,'initial H^2',1+Q(beam,9))
        w=[evolve(j,beam) for j in range(7)]
        bank.append(w)
        for j,(length,frequency) in enumerate(w):print(j,length,frequency)
        for i in (0,1):
            order=sorted(range(7),key=lambda j:w[j][i].a)
            print(('Length','Frequency')[i],'order',order)
            g=min(w[b][i].a-w[a][i].b for a,b in zip(order,order[1:]))
            print('Lower gap',g,'/',U)
            assert g*2000>U
    biases=[x[1].a-y[1].b for x,y in zip(*bank)]
    print('Minimum frequency decrease when including light',min(biases),'/',U)
if __name__=='__main__':main()
