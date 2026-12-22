"""The two labs measure their swap signs locally. Includes a phase noise control."""
from fractions import Fraction as F
from math import log,sqrt,cos,sin,pi,comb,tanh
import numpy as np
if not __debug__:raise RuntimeError('Enable assertions')
p,q=F(51,100),F(52,100)
a,b=p*p*(1-q),(1-p)**2*q
assert (a,b)==(F(31212,250000),F(31213,250000))
dx=log(float(b/a))
ap,aq=log(51/49),log(13/12)
assert abs(aq-2*ap-dx)<1e-15
assert ap/aq>0
def prob(phi,visibility=1.):
    return float((a+b)/2)-visibility*sqrt(a*b)*cos(phi)

weights=np.kron(np.kron([.51,.49],[.51,.49]),[.52,.48])
S=np.eye(8)
S[[1,6]]=S[[6,1]]
assert abs(weights[1]-float(a))<1e-15 and abs(weights[6]-float(b))<1e-15
P=[(np.eye(8)+s*S)/2 for s in [1,-1]]
Q=[np.kron(u,v) for u in P for v in P]
assert np.array_equal(sum(Q),np.eye(64))
def check(t,u,v):
    A=np.array([1,0]);alpha=np.kron(np.kron(np.exp(1j*t*ap*A),np.exp(1j*t*ap*A)),np.exp(1j*u*aq*A))
    def vec(s):
        z=alpha*np.tile([s,1],4)
        return np.diag(np.sqrt(weights)*z).ravel()
    r=np.array([sum(w*np.linalg.norm(op@vec(s))**2 for w,s in [((1+v)/2,1),((1-v)/2,-1)]) for op in Q])
    assert abs(r.sum()-1)<1e-12
    assert abs(r[1]+r[2]-prob(u*aq-2*t*ap,v))<2e-12
    return r[1]+r[2]

print('probabilities',a,b,'log ratio %.13g'%dx)
print('T for a relative half turn %.6f'%(pi/dx))
for t in [0,1,100,pi/dx]:
    r=check(t,t,1.)
    print('common t=%12.6f   mismatch %.12g   at least one in 32 %.12g'%(t,r,1-(1-r)**32))
for t in [0,1,17,90]:
    for u in [0,1,pi/aq,91]:
        for v in [0,.1,.8,.99,1]:check(t,u,v)
hit=check(0,pi/aq,1.)
assert (1-hit)**32<.000102
assert 1-(1-check(100,100,1))**32<.000021
print('split case %.12g   miss in 32 %.12g'%(hit,(1-hit)**32))
# Effective visibility and exchange phase can be independently calibrated.
# Confidence against the specified model relies on independently known lower bounds.
def tail(n,r,k):return sum(comb(n,j)*r**j*(1-r)**(n-j) for j in range(k,n+1))
# With v >= .99, relative phase error <= .02 and binary mismatch flip rate <= .002
# under either hypothesis, conservative independent-trial bounds via monotonicity.
v=.99
hi=prob(100*dx+.02,v)
lo=prob(pi-.02,v)
hi=.002+.996*hi
print('noise control per-trial common <= %.9f   split >= %.9f'%(hi,lo))
print('noise control at least 3 of 48   false alarm <= %.9g   miss <= %.9g'%(tail(48,hi,3),tail(48,1-lo,46)))
print('gain witnesses for the same two types of record')
for n in [1,2,20,1000,5000,10000]:
    gap,j,l=min((abs(ap*j-aq*l),j,l) for l in range(1,n+1,2)
                 for j in [min(n,round(aq*l/ap))])
    print('pairs of each type %5d   exponents %5d %5d   gain %.5f'%(n,j,l,1/tanh(gap/4)))
print('All local projector checks passed.')
