"""Spectral check of the optimal single missed mode, with fixed one-bit rule on all memory."""
from math import sqrt, cos, sin, pi
from itertools import product
import numpy as np

cycle=[0,2,5,1,6,4,3,7]
rows=list(product(range(2),repeat=2))
masks={tuple(2*i+j for i,row in enumerate(rows) for j in range(2)
             if a[u[i]][j]!=row[j])
       for u in product(range(2),repeat=4) for a in product(rows,repeat=2)}
edges=[tuple(sorted([cycle[i],cycle[(i+1)%8]])) for i in range(8)]
edges.extend(tuple(sorted([cycle[i],cycle[i+4]])) for i in range(4))
assert set(edges)=={e for e in masks if len(e)==2}
a=2/(6-sqrt(2))
w=np.array([a]*8+[1-2*a]*4)
inc=np.array([[int(i in e) for i in range(8)] for e in edges],dtype=float)
def check(x,y):
    np.testing.assert_allclose(x,y,atol=2e-13,rtol=0)
check(inc.T@w,np.ones(8))
Q=inc.T@np.diag(w)@inc
r=a*(2-sqrt(2))
check(np.linalg.eigvalsh(Q)[:3],np.full(3,r))
d=sqrt(r/32)
f=57/64+7*d/16
print(f"Weighted spectral floor {r:.12f}. Guaranteed false return {f:.12f}.")
v=np.zeros((8,3))
for i,label in enumerate(cycle):
    v[label,:]=[sqrt(2*a)*cos(3*pi*i/4),sqrt(2*a)*sin(3*pi*i/4),sqrt(1-2*a)*(-1)**i]
v/=sqrt(8)
check(v.sum(axis=0),np.zeros(3))
check(np.linalg.norm(v),1)
check(np.sum((inc@v)**2,axis=1),np.full(12,r/4))
J=np.kron(np.ones((8,1))/sqrt(8),np.eye(3))
full=np.column_stack((J,v.reshape(-1)))
check(full.T@full,np.eye(4))
def score(mask):
    val=np.repeat([.75 if i in mask else 1. for i in range(8)],3)
    return np.linalg.norm(full.T*val,ord=2)**2
vals={mask:score(mask) for mask in masks}
check(max(vals.values()),f)
check(min(vals[e] for e in edges),f)
print("Rank-four acceptance on 8 x 3 dimensions attains this value.")
print("Checked all 88 profiles applied uniformly across the three memory modes.")
# Allow different rules per memory direction. This differs from the tightness claim.
vturn=np.zeros_like(v)
for j in range(3):
    vturn[:,j]=v[:,j]
cross=[max((col[i]+col[k])**2 for i,k in edges) for col in vturn.T]
assert sum(cross)>r/4
print("Allowing different rules across memory invalidates the equal-cross-norm argument.")
