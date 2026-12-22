"""Closed intervals on the grid 1/S. All operations use integers."""
from fractions import Fraction as Q
from math import factorial, isqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

S=100_000_000
LIMIT=2**63-1

def guard(n):
    if type(n) is not int or n>LIMIT:
        raise OverflowError(n)

def size(v):
    return max(abs(int(v.min())),abs(int(v.max())))

def raw(x):
    return B(x,x)

def box(x):
    if isinstance(x,B):return x
    if isinstance(x,np.ndarray):
        assert x.dtype==np.int64
        guard(size(x)*S)
        return raw(x*S)
    assert isinstance(x,(int,Q))
    y=Q(x)*S
    return B(y//1,-(-y//1))

def fmt(x):
    x=int(x)
    return ('-' if x<0 else '')+f'{abs(x)//S}.{abs(x)%S:08}'

class B:
    def __init__(self,l,h):
        self.l,self.h=np.asarray(l,np.int64),np.asarray(h,np.int64)
        assert self.l.shape==self.h.shape and np.all(self.l<=self.h)
        self.bound=max(size(self.l),size(self.h))
        guard(self.bound)
    def __getitem__(self,i):return B(self.l[i],self.h[i])
    def __neg__(self):return B(-self.h,-self.l)
    def __add__(self,v):
        v=box(v)
        guard(self.bound+v.bound)
        return B(self.l+v.l,self.h+v.h)
    __radd__=__add__
    def __sub__(self,v):return self+-box(v)
    def __rsub__(self,v):return box(v)+-self
    def __mul__(self,v):
        v=box(v)
        guard(self.bound*v.bound)
        a,b,c,d=self.l*v.l,self.l*v.h,self.h*v.l,self.h*v.h
        return B(np.minimum(np.minimum(a,b),np.minimum(c,d))//S,
                 -((-np.maximum(np.maximum(a,b),np.maximum(c,d)))//S))
    __rmul__=__mul__
    def __truediv__(self,v):
        if isinstance(v,int):
            assert 0<v<=LIMIT
            return B(self.l//v,-((-self.h)//v))
        v=box(v)
        assert v.l.min()>0
        guard(self.bound*S)
        return B((self.l*S)//np.where(self.l<0,v.l,v.h),
                 -((-self.h*S)//np.where(self.h<0,v.h,v.l)))
    def __rtruediv__(self,v):return box(v)/self
    def __pow__(self,n):
        assert isinstance(n,int) and n>=1
        if n==1:return self
        if n==2:
            y=self*self
            return B(np.maximum(0,y.l),y.h)
        if n%2==0:return (self**(n//2))**2
        return self*(self**(n-1))
    def max(self):return B(self.l.max(),self.h.max())
    def ravel(self):return B(self.l.ravel(),self.h.ravel())
    @property
    def T(self):return B(self.l.T,self.h.T)
    def __matmul__(self,v):
        # X Y - L R = (X - L) Y + L (Y - R) with L,R lower endpoints.
        v=box(v)
        guard(2*max(self.bound,v.bound))
        a,b=self.h-self.l,v.h-v.l
        n=self.l.shape[-1]
        guard(n*(size(self.l)*size(v.l)+size(a)*v.bound+size(self.l)*size(b)))
        z=self.l@v.l
        err=a@np.maximum(abs(v.l),abs(v.h))+abs(self.l)@b
        return B((z-err)//S,-((-z-err)//S))
    def cumulative(self):
        guard(len(self.l)*self.bound)
        return B(np.cumsum(self.l,axis=0),np.cumsum(self.h,axis=0))

def join(a,b):return B(np.concatenate([a.l,b.l]),np.concatenate([a.h,b.h]))
def small(a,b):
    a,b=box(a),box(b)
    return B(np.minimum(a.l,b.l),np.minimum(a.h,b.h))
def big(a,b):return -small(-box(a),-box(b))
def choose(mask,a,b):
    a,b=box(a),box(b)
    return B(np.where(mask,a.l,b.l),np.where(mask,a.h,b.h))
def root(x):
    # The expression under this root is analytically nonnegative.
    x=box(x)
    assert np.all(x.h>=0)
    def lo(a):
        return np.array([isqrt(max(0,int(v))*S) for v in a.flat],np.int64).reshape(a.shape)
    return B(lo(x.l),lo(x.h)+1)

def atan_inv(n):
    t=sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(10))
    return t,t+Q(1,21*n**21)
a,b=atan_inv(5)
c,d=atan_inv(239)
pi=B(box(16*a-4*d).l,box(16*b-4*c).h)

def step(x):
    # The clamp at 48 alters the step by less than a grid unit.
    assert 48**8>S*factorial(8)
    u=small(big(x,Q(1,64)),Q(63,64))
    z=small(big(1/u-1/(1-u),-48),48)
    v=-big(z,-z)/64
    assert v.bound*4<=3*S and Q(3,4)**15*S<factorial(15)
    p=box(1)
    for j in range(14,0,-1):p=1+(v/j)*p
    y=(p+B(-1,1))**64
    r=choose(z.l>=0,y/(1+y),1/(1+y))
    m=np.maximum(-z.l,z.h)
    r=choose((z.l<0)&(z.h>=0),box(Q(1,2))+B(-m,m)/4,r)
    return small(1,big(0,r+B(-1,1)))

def trig(x):
    guard(x.bound+pi.bound)
    n=(x.l+pi.l//4)//(pi.l//2)
    u=x-box(n)*pi/2
    assert u.bound*5<=4*S and Q(4,5)**16*S<factorial(16)
    s=c=box(1)
    for i in range(7,0,-1):
        s=1-u*u*s/(2*i*(2*i+1))
        c=1-u*u*c/(2*i*(2*i-1))
    s=s*u+B(-1,1)
    c=c+B(-1,1)
    k=n%4
    return (choose(k==0,s,choose(k==1,c,choose(k==2,-s,-c))),
            choose(k==0,c,choose(k==1,-s,choose(k==2,-c,s))))
