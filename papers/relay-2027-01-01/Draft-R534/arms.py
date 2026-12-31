from itertools import product, combinations
from collections import Counter
import numpy as np
labels=list(product([0,1],repeat=2))
def missed(enc,a,b):
 return tuple(2*i+j for i,x in enumerate(labels) for j in range(2) if (a,b)[enc[i]][j]!=x[j])
M=Counter(missed(e,a,b) for e in product([0,1],repeat=4) for a in labels for b in labels)
G=sorted(e for e in M if len(e)==2)
B=np.array([[int(j in e) for j in range(8)] for e in G])

from math import sqrt
assert [list(e) for e in G]==[[0,2],[0,6],[0,7],[1,5],[1,6],[1,7],[2,4],[2,5],[3,4],[3,5],[3,7],[4,6]]
assert B.shape==(12,8) and (B.sum(axis=0)==3).all()
print('256 strategies. Twelve extremal miss pairs:',G)

def determinant(raw):
 a=[list(map(int,row)) for row in raw]
 d=1;sgn=1
 for i in range(len(a)-1):
    p=next((k for k in range(i,len(a)) if a[k][i]),None)
    if p is None:return 0
    if p!=i:
        a[i],a[p]=a[p],a[i];sgn*=-1
    for j in range(i+1,len(a)):
        for k in range(i+1,len(a)):
            x=a[j][k]*a[i][i]-a[i][k]*a[j][i]
            assert x%d==0
            a[j][k]=x//d
    d=a[i][i]
 return a[-1][-1]*sgn

for x in range(9):
 assert determinant(x*np.eye(8,dtype=int)-B.T@B)==(x-2)*(x-4)**2*(x-6)*(x*x-4*x+2)**2
print('Exact characteristic polynomial at nine points. Least eigenvalue 2-sqrt(2).')
# Positive equal degree weightings are convex combinations of perfect matchings here.
# See Arms.md for the proof excluding disjoint odd cycles.
assert all(len(set(sum(t,())))!=3 for t in combinations(G,3))
match=[set(c) for c in combinations(range(12),4) if all(B[list(c)].sum(axis=0)==1)]
supports={tuple(sorted(set.union(*t))) for k in range(1,len(match)+1) for t in combinations(match,k)}
def full(s):
 v=B[list(s)]
 return determinant(v.T@v)>0
work=sorted((len(s),s) for s in supports if full(s))
assert work[0][0]==10
w=np.array([1,1,1,1,1,1,0,2,2,0,1,1])
assert (B.T@w==3).all() and full(np.flatnonzero(w))
print(len(match),'perfect matchings.',len(supports),'nonempty supports.')
print('Minimum supported pairs for a positive balanced full rank test:',work[0][0])
# Synthetic Fourier, perturbation, saturation and unseen modes.
rng=np.random.default_rng(534)
def norm2(z):return np.linalg.norm(z)**2
for _ in range(50):
 z=rng.standard_normal((8,4))+1j*rng.standard_normal((8,4))
 t=z.sum(axis=0)
 d=norm2(z-t/8)
 gap=norm2(t-B@z)-27/4*norm2(t)
 assert abs(gap-norm2(B@(z-t/8)))<1e-9
 assert (2-sqrt(2))*d<=gap+1e-9
_,v=np.linalg.eigh(B.T@B)
assert abs(norm2(B@v[:,0])-(2-sqrt(2)))<1e-11
a=np.ones(8)/sqrt(8)
R=np.outer(a,a)
for pair in G:
 x=a.copy();x[list(pair)]=0
 assert abs(norm2(R@x)-9/16)<1e-12
# An extra undetected mode can pass even an arbitrary arm.
bad=np.kron(R,np.diag([1,0]))+np.kron(np.eye(8),np.diag([0,1]))
assert np.allclose(bad@bad,bad)
assert norm2(bad@np.eye(16)[1])==1
print('50 complex examples and sharp stability direction passed. Unseen mode reaches 1.')
