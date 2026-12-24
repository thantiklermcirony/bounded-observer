"""Exact enclosures for four delays and the best pair, followed by independent matrix tests."""
from math import acos, pi, sqrt
from fractions import Fraction as F
import numpy as np

class Interval:
    def __init__(self,l,h=None):
        self.l,self.h = F(l),F(l if h is None else h)
        assert self.l<=self.h
    def __add__(self,v):
        v=wrap(v)
        return Interval(self.l+v.l,self.h+v.h)
    __radd__=__add__
    def __neg__(self):
        return Interval(-self.h,-self.l)
    def __sub__(self,v):
        return self+(-v)
    def __rsub__(self,v):
        return v+(-self)
    def __mul__(self,v):
        v=wrap(v)
        a=[x*y for x in (self.l,self.h) for y in (v.l,v.h)]
        return Interval(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(self,q):
        return self*F(1,q)
    def size(self):
        return max(abs(self.l),abs(self.h))

def wrap(x):
    return x if isinstance(x,Interval) else Interval(x)
def bound(x,n,d):
    assert x.size()<F(n,d)
def leg(x,top):
    p=[wrap(1),x]
    for n in range(1,top):
        p.append(((2*n+1)*x*p[-1]-n*p[-2])/(n+1))
    return p
def tail(x,p,l,m):
    a,b=p[l-1:l+1]
    v=a-x*b
    diff=v*v+(1-x*x)*(b*b-m*m)
    assert diff.h<0 and x.size()<1

def surd(a,b):
    return Interval(F(a,10**12),F(b,10**12))
c=surd(809016994374,809016994375)
s=surd(587785252290,587785252295)
assert 4*c.l**2-2*c.l-1<0<4*c.h**2-2*c.h-1
assert s.l**2 < 1-c.h**2 < 1-c.l**2 < s.h**2
assert 1- s.h**2>F(1,3) and s.l**2>F(1,3)
nodes=[wrap(0),c,s]
pp=[leg(x,8) for x in nodes]
print('Exact rational enclosure checks. Four delays divided by T = 0, 1/5, 1/2, 7/10')
print('Off-diagonal absolute row sums in unscaled Gram matrices')
print('l=2 sum = 1 by c^2+s^2=1 and both squares > 1/3')
for l,k in enumerate([485,979,510,916,598],3):
    assert sum(p[l].size() for p in pp) < F(k,1000)
    print('l=%d sum < %.3f'%(l,k/1000))
for x,p,m in zip(nodes,pp,[274,385,324]):
    tail(x,p,8,F(m,1000))
print('l>=8 strict bounds 0.274+0.385+0.324 = 0.983 by recurrence')
x=surd(289897948556,289897948557)
assert 5*x.l**2+2*x.l-1<0<5*x.h**2+2*x.h-1
pair=leg(x,7)
for l in range(4,7):
    bound(pair[l],35,100)
tail(x,pair,7,F(37,100))
assert (1-3*x.h**2)/2>F(37,100)
y=(sqrt(6)-1)/5
m=(1-3*y*y)/2
print('Best pair spacing/T %.9f, largest nonconstant singular value %.9f'%(acos(y)/pi,m))
print('Three settings at optimum would require |mu_3| >= 8/9 and <= 3/5')
assert F(8,9)>F(3,5)

def calc(d,times,weights=None):
    if weights is None:
        weights=np.ones(len(times))/len(times)
    k=np.arange(1,d)
    J=np.diag(np.sqrt(k*(d-k))/2,1)
    e,v=np.linalg.eigh(J+J.T)
    ops=[(v*np.exp(-1j*pi*e*t))@v.T for t in times]
    columns=np.hstack([np.sqrt(w)*np.column_stack(
        [(np.outer(a,a.conj())-np.eye(d)/d).ravel() for a in u.T])
        for w,u in zip(weights,ops)])
    direct=np.linalg.eigvalsh(columns.conj().T@columns)
    z=np.cos(pi*np.subtract.outer(times,times))
    a,b=np.ones_like(z),z
    pred=[]
    for l in range(1,d):
        pred.extend(np.linalg.eigvalsh(b*np.sqrt(np.outer(weights,weights))))
        a,b=b,((2*l+1)*z*b-l*a)/(l+1)
    assert np.max(abs(direct-np.sort(pred+[0]*len(times))))<1e-10
    return 1-direct[-1]

for d in [2,3,4,5,8,12,17,24,33]:
    assert abs(calc(d,[0,.2,.5,.7])-.5)<1e-10
    calc(d,[.012,.366,.524,.764,.931],[.1,.2,.4,.05,.25])
    if d>=4:
        assert abs(calc(d,[0,acos(y)/pi])-(1-m)/2)<1e-10
print('Matrix check from clock Hamiltonian, d = 2,3,4,5,8,12,17,24,33 passed')
for times in [[0],[0,1],[0,.5],[0,acos(y)/pi],[0,1/3,2/3],[0,.25,.5,.75],[0,.2,.5,.7],[0,.2,.4,.6,.8]]:
    print('d=17 gap %.9f    '%max(0,calc(17,times)),','.join('%.6f'%t for t in times))
