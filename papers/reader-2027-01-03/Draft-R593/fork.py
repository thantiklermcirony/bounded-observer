"""Stress ambiguity checks, including menu members that fail to resolve."""
from itertools import product, combinations
from math import comb
from pathlib import Path
from fractions import Fraction as F
import sys,numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Draft-R592'))
from orientations import POINTS
from relation import rank,symbol,annihilator,dual_map,S,items
g=np.diag([1,-1,-1,-1])
normals=[np.array([16,*p]) for p in POINTS]
def flatten(A):return [A[i,j] for i,j in items]
def tilt_test():
    # Use V={g,w w^T}. An orientation with w.x=0 does not resolve.
    # Search with actual integer tests, no rounded rank cutoffs.
    D=dual_map().reshape(200,10)
    rng=[np.array(w) for w in product(range(-2,3),repeat=4) if w!=(0,0,0,0)]
    rng.sort(key=lambda w:-sum(x@w==0 for x in normals))
    for w in [rng[0],np.array([0,1,0,0]),np.array([1,0,0,0])]:
        V=[g,np.outer(w,w)]
        used=[x for x in normals if rank(np.stack([A@x for A in V]))==2]
        witness=[x for x in normals if x@w==0]
        assert len(used)+len(witness)==38
        assert rank(np.vstack([symbol(x) for x in used]))==20
        Z=np.vstack([np.kron(annihilator(x,V),symbol(x)) for x in normals])
        assert rank(Z)==150 and not (Z@D).any()
        assert all(not annihilator(x,V).any() for x in witness)
        print('w',w.tolist(),'unresolved',len(witness),'resolving',len(used),'curvature 20, lift 150')
    # Independent stress and curvature dimensions in the upper-index convention.
    B=dual_map().reshape(10,20,10)
    G=B@np.array(flatten(g))
    assert rank(G)==10
    directions=[np.array([1,*p]) for p in ([1,0,0],[-1,0,0],[0,1,0],
        [0,-1,0],[0,0,1],[0,0,-1])]
    directions.extend(np.array([5,*p]) for p in [[3,4,0],[3,0,4],[0,3,4]])
    obs=np.array([[x@P@x for P in S] for x in directions])
    assert rank(obs)==9 and not (obs@flatten(g)).any()
    u=np.array([1,0,0,0])
    v=np.array([5,3,0,0])
    assert v@g@v==16
    curves=np.array([flatten(np.outer(u,u)),flatten(np.outer(v,v))]).T
    A=obs@curves
    assert rank(A[:2])==2
    for j in range(3):
        J=np.block([[np.eye(20,dtype=int),np.zeros((20,j),int)],[obs@G,A[:,:j]]])
        assert rank(J)==20+j and rank(J[:20])==20
        print('Fixed geometry. Curvature rank 20, combined rank',rank(J),'hidden dimensions',j)
    det=F(int(A[0,0]*A[1,1]-A[1,0]*A[0,1]),16)
    assert det==F(-15,4)
    print('Nine null readings rank 9. Dust response determinant',det)
def packing():
    for bits in [2,4,8,12,16]:
        epsilon=F(1,2**bits)
        m=1+int(1/(3*epsilon))
        assert F(1,m-1)>2*epsilon
        print('Resolution 2^-'+str(bits),'unit interval words',m,'unit square words',m*m,'bits', (m*m-1).bit_length())
    # A vanishing derivative of curvature at a point alone cannot establish ambiguity.
    vals=list(range(-60,61))
    assert len({v**3 for v in vals})==len(vals)
    print('Fold control t^3 injective on all',len(vals),'values including singular centre')
if __name__=='__main__':
    tilt_test()
    packing()
