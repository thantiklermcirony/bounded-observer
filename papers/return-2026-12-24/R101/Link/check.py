"""One clock, two ways of propagating it. Model calculation only."""
from math import pi,sqrt
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm,eigh
X=np.array([[0.,1],[1,0]])
Z=np.diag([1.,-1.])
I=np.eye(2)
k=sqrt(65/3)
t=pi/(2*sqrt(77/3))
def test(scale,offset,p=0.):
    def H(u):return u*np.kron(np.eye(len(scale)),X)+np.kron(np.diag(scale),Z)+np.kron(np.diag(offset),I)
    u,v=[expm(-1j*t*H(z)) for z in [p+k,p-k]]
    j=(u-v)/2
    V=u.conj().T@v
    e=np.linalg.eigvalsh(j.conj().T@j)
    n=len(V)
    r1=np.trace(V).real/n
    r2=np.trace(V@V).real/n
    assert abs(1+r2-2*r1*r1-8*np.var(e))<1e-11
    return u,v,r1,r2,e
def optimal(u,v):
    p=np.array([1,0,1,0])/sqrt(2)
    m=np.array([1,0,-1,0])/sqrt(2)
    f=np.outer(p,p)-np.outer(m,m)
    return .5+.25*sum(abs(np.linalg.eigvalsh(w@f@w.conj().T)).sum() for w in [(u+v)/2,(u-v)/2])
A=test([2,9],[0,0]);B=test([2,2],[0,7])
for name,T in [('mass',A),('offset',B)]:
    u,v,r1,r2,e=T
    print('%s: r1 %.9f, r2 %.9f, witness %.9f, phase success %.9f'%(name,r1,r2,1+r2-2*r1*r1,optimal(u,v)))
assert abs(optimal(*A[:2])-(1+sqrt(12/77))/2)<1e-12
assert abs(optimal(*B[:2])-1)<1e-12
assert F(65,3)/(F(65,3)+4)==F(65,77)
assert F(65,3)+81==4*(F(65,3)+4)
for p in [0,.2,-.3,4.]:
    _,_,_,_,e=test(np.full(8,2),range(8),p)
    assert np.ptp(e)<1e-12
_,_,u,v,e=test(np.arange(2,10),np.zeros(8))
print('Full clock as mass, normalized two-return witness %.9f'%(1+v-2*u*u))
assert np.ptp(e)>.84
print('Positive branch energy gap at |p|=12: mass %.9f, additive offset 7.000000000'%(sqrt(81+144)-sqrt(4+144)))
