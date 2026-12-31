"""Two information paths to a fair-looking record. No device input."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import numpy as np


def coin(same):
    return F(3,4) if same else F(1,4)


def live(feedback):
    cells=Counter()
    win=F(0)
    for i,a,x,b,y in product(range(2), repeat=5):
        hit=x==a
        high=a==i
        repeat=F(1,2)
        if feedback:
            repeat={(True,True):F(2,3),(True,False):F(0),
                    (False,True):F(1),(False,False):F(1,3)}[high,hit]
        path=F(1,4)*coin(x==i)*(repeat if a==b else 1-repeat)*coin(y==x)
        cells[i,a,b]+=path
        if hit and y==b:
            win+=path
    assert len(cells)==8 and set(cells.values())=={F(1,8)}
    return win


def common(rng,n,k,T):
    eye=np.eye(n,dtype=complex)
    sectors=[eye[:,j::k] for j in range(k)]
    P=[q@q.conj().T for q in sectors]
    L=[]
    for p in P:
        q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        L.append(p@q)
    # Maximize the conditional success over every preassigned state in that sector.
    floors=[];caps=[]
    for c in product(range(k),repeat=T):
        K=eye.copy()
        for a in c:
            K=L[a]@K
        for v in sectors:
            s=np.linalg.svd(K@v,compute_uv=False)**2
            floors.append(s[0])
            caps.append(sum(s))
    assert abs(sum(caps)-n)<1e-8
    assert sum(floors)<=n+1e-8
    law=rng.dirichlet(np.ones(len(caps)))
    assert np.dot(law,floors)<=sum(sorted(law,reverse=True)[:n])+1e-8
    assert np.dot(law,floors)<=n/len(law)+.5*sum(abs(law-1/len(law)))+1e-8


if __name__=='__main__':
    assert __debug__
    assert live(True)==F(5,16) and live(False)==F(1,4)
    print("Eight equally weighted joint cells in both conditions.")
    print("Live",live(True),"Independent replay",live(False))
    rng=np.random.default_rng(10524)
    for _ in range(60):
        for case in [(2,2,2),(5,2,4),(6,3,3),(8,4,2)]:
            common(rng,*case)
    print("240 correlated quantum launch optimizations passed.")
