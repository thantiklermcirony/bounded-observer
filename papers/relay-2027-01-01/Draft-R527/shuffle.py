"""Prospective match-vs-independent test, exact tail, finite examples."""
from math import cos, pi, sqrt, log2, log, ceil
from scipy.stats import binom
import numpy as np

def kl(p,q):
    return p*log2(p/q)+(1-p)*log2((1-p)/(1-q))

# In tag 0 always reply + on every input. In tag 1 use equal angles.
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
I=np.eye(2)
def score(u,tag):
    angles=np.arange(6)*pi/6
    M=[cos(a)*Z+np.sin(a)*X if tag else I for a in angles]
    M.append(-M[0])
    return sum(u@np.kron(a,b)@u for a,b in zip(M,M[1:]))
zero=np.array([1.,0,0,0])
phi=np.array([1.,0,0,1])/sqrt(2)
S=np.array([[score(u,t) for t in (0,1)] for u in (zero,phi)])
assert np.allclose(S,[[4,1.5*sqrt(3)],[4,3*sqrt(3)]])
p=.5+np.trace(S)/24
q=.5+np.mean(S)/12
delta=p-q
print('Signed sums for each source and tag, columns constant and equal angle')
for row in S: print(' '.join(f'{x:.8f}' for x in row))
print('Matched and independently drawn tag win probabilities',f'{p:.9f}',f'{q:.9f}')
print('Gap',f'{delta:.9f}','binary relative entropy',f'{kl(p,q):.9f}','bits')

# Fresh 1/2 arm choice. Count a matched win or an independent loss.
n=np.arange(1,20001)
k=binom.ppf(.99,n,.5).astype(int)+1
power=binom.sf(k-1,n,(1+delta)/2)
idx=np.flatnonzero(power>=.95)[0]
N=int(n[idx]); K=int(k[idx])
print(f'Fixed raw trial cap {N} matched wins or independent losses >= {K}')
print('Null risk',f'{binom.sf(K-1,N,.5):.8f}','power',f'{power[idx]:.8f}')

N2=50000; alpha=.01
k2=ceil(N2*(1+.04)/2)
lb=2*k2/N2-1-sqrt(2*log(1/alpha)/N2)
print(f'If {k2} successes among {N2}, lower gap {lb:.8f}, information >= {2*lb*lb/log(2):.8f} bits')
print(f'Forecast probability at least that many {binom.sf(k2-1,N2,(1+delta)/2):.8f}')

# New independent sample: can ANY blind two-qubit strategy meet the rate?
from inverse import six
for v in (.5,.55):
    p0=.5+six(v)/12
    cut=binom.ppf(.99,n,p0).astype(int)+1
    strength=binom.sf(cut-1,n,p)
    j=int(np.flatnonzero(strength>=.95)[0])
    print(f'Blind pooled-state cap if V<={v:.2f}: {p0:.8f}, raw {n[j]}, wins >= {cut[j]}')
    print(f'False positive <= {binom.sf(cut[j]-1,n[j],p0):.8f} power {strength[j]:.8f}')

cases=0
for m in range(2,30):
    i,j=np.indices((m,m))
    for h in range(1,m):
        success=((j-i)%m<h)
        q=h/m
        for p in [.12,.41,.72,.99]:
            T=np.where(success,p/(m*h),(1-p)/(m*(m-h)))
            assert np.allclose(T.sum(axis=0),1/m) and np.allclose(T.sum(axis=1),1/m)
            assert abs(T[success].sum()-p)<1e-10 and abs(success.mean()-q)<1e-10
            assert abs((T*np.log2(T*m*m)).sum()-kl(p,q))<1e-10
            cases+=1
print(cases,'finite examples attaining the information inequality, no trials performed')
