"""Small directed binary64 intervals for this certificate. See Turning.md."""
import numpy as np
def below(x): return np.nextafter(x,-np.inf)
def above(x): return np.nextafter(x,np.inf)
def box(x): return x if isinstance(x,B) else B(x)
class B:
    __array_priority__=2000
    def __init__(self,x,y=None):
        if y is None:
            a=np.asarray(x,dtype=float)
            self.l,self.h=below(a),above(a)
        else:
            self.l,self.h=np.asarray(x,float),np.asarray(y,float)
    def __getitem__(self,i):return B(self.l[i],self.h[i])
    def __neg__(self):return B(-self.h,-self.l)
    def __add__(self,v):
        v=box(v)
        return B(below(self.l+v.l),above(self.h+v.h))
    __radd__=__add__
    def __sub__(self,v):return self+-box(v)
    def __rsub__(self,v):return box(v)+-self
    def __mul__(self,v):
        v=box(v)
        a,b,c,d=self.l*v.l,self.l*v.h,self.h*v.l,self.h*v.h
        return B(below(np.minimum(np.minimum(a,b),np.minimum(c,d))),
                 above(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=box(v)
        assert np.min(v.l)>0
        return self*B(below(1/v.h),above(1/v.l))
    def __rtruediv__(self,v):return box(v)/self
    def __pow__(self,n):
        assert isinstance(n,int) and n>=1
        if n==1:return self
        if n==2:
            y=self*self
            return B(np.maximum(0.,y.l),y.h)
        if n%2==0:return (self**(n//2))**2
        return self*(self**(n-1))
    def max(self):return B(self.l.max(),self.h.max())
    def ravel(self):return B(self.l.ravel(),self.h.ravel())
    @property
    def T(self):return B(self.l.T,self.h.T)
    def __matmul__(self,v):
        v=box(v)
        assert self.l.shape[-1]<=2048
        z=self.l@v.l
        a,b=self.h-self.l,v.h-v.l
        error=2*((np.abs(self.l)+a)@b+a@np.abs(v.l))+1.e-11*(np.abs(self.l)@np.abs(v.l))+1.e-270
        return B(below(z-error),above(z+error))
    def cumulative(self):
        assert len(self.l)<=2048
        err=1.e-11*np.cumsum(np.maximum(abs(self.l),abs(self.h)),axis=0)+1.e-270
        return B(below(np.cumsum(self.l,axis=0)-err),above(np.cumsum(self.h,axis=0)+err))
def join(a,b):return B(np.concatenate([a.l,b.l]),np.concatenate([a.h,b.h]))
def small(a,b):
    a,b=box(a),box(b)
    return B(np.minimum(a.l,b.l),np.minimum(a.h,b.h))
def big(a,b):return -small(-box(a),-box(b))
def choose(mask,a,b):
    a,b=box(a),box(b)
    return B(np.where(mask,a.l,b.l),np.where(mask,a.h,b.h))
def root(x):
    x=box(x)
    assert np.all(x.h>=0)
    return B(below(np.sqrt(np.maximum(0,x.l))),above(np.sqrt(x.h)))
def exact(x): return B(x,x)
pi=B(3.141592653589793)
def step(x):
    # Monotone clamp of the exponent. The missing tails are < 1e-19.
    u=small(big(x,1/64),63/64)
    z=small(big(1/u-1/(1-u),-48),48)
    v=-big(z,-z)/64
    p=box(1)
    for j in range(22,0,-1):p=1+(v/j)*p
    y=(p+B(-1e-22,1e-22))**64
    r=choose(z.l>=0,y/(1+y),1/(1+y))
    # Handle inputs straddling the midpoint with a Lipschitz bound.
    mid=(z.l<0)&(z.h>=0)
    assert np.all((z.h-z.l)[mid]<1e-10)
    r=choose(mid,B(.4999999999,.5000000001),r)
    return small(1,big(0,r+B(-1e-18,1e-18)))
def trig(x):
    # Taylor on a small interval around an integer multiple of pi/2.
    n=np.rint(x.l*2/np.pi)
    u=x-exact(n)*pi/2
    assert np.max(np.maximum(abs(u.l),abs(u.h)))<.8
    s=c=box(1)
    for i in range(10,0,-1):
        s=1-u*u*s/(2*i*(2*i+1))
        c=1-u*u*c/(2*i*(2*i-1))
    s=s*u+B(-1e-22,1e-22)
    c=c+B(-1e-22,1e-22)
    k=n%4
    return (choose(k==0,s,choose(k==1,c,choose(k==2,-s,-c))),
            choose(k==0,c,choose(k==1,-s,choose(k==2,-c,s))))
