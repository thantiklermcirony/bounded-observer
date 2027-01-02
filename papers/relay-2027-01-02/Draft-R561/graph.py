"""Blind row/column reconstruction using only replay composition and Bell probabilities."""
from itertools import permutations,combinations
import numpy as np
from symmetry.internal import dag,lost
from carried import wave
rng=np.random.default_rng(31561)
if not __debug__:raise RuntimeError("Enable assertions")

def graph(x,e):
    n=len(x)
    reject=lost(x[:,None]@x[None,:])
    inv=reject.argmin(1)
    assert np.all(reject[np.arange(n),inv]<1e-18)
    assert np.all(inv[inv]==np.arange(n))
    resid=x[inv,None,None]@x[None,:,None]@x[inv][None,None,:]
    # Separation diagnostic using exact expected Bell rejection over uniform powers.
    # Averages over powers 1,...,ceil(16/e) are obtained by a geometric sum.
    N=int(np.ceil(16/e))
    lambdas=np.linalg.eigvals(resid)
    w=np.angle(lambdas[...,None,:]*np.conj(lambdas[...,:,None]))/(2*np.pi)
    avg=1-(np.cos(np.pi*(N+1)*w)*np.sinc(N*w)/np.sinc(w)).mean((-2,-1))
    score=avg.min(-1)
    np.fill_diagonal(score,1)
    A=score<.15
    assert np.array_equal(A,A.T)
    assert np.all(A.sum(1)==6)
    blocks=[]
    for ids in combinations(range(n),4):
        if all(A[i,j] for i,j in combinations(ids,2)):blocks.append(set(ids))
    assert len(blocks)==10
    # Color the intersection graph of the ten maximal cliques.
    color={0:0}
    stack=[0]
    while stack:
        j=stack.pop()
        for i,b in enumerate(blocks):
            if i==j or not b&blocks[j]:continue
            assert len(b&blocks[j])==1
            if i in color:assert color[i]!=color[j]
            else:
                color[i]=1-color[j]
                stack.append(i)
    rows=[b for i,b in enumerate(blocks) if color[i]==0]
    cols=[b for i,b in enumerate(blocks) if color[i]==1]
    assert len(rows)==len(cols)==5
    y=np.full((n,2),-1)
    for h,row in enumerate(rows):
        col,=[b for b in cols if not b&row]
        y[list(row),0]=h
        y[list(col),1]=h
    assert (y>=0).all() and np.array_equal(y[:,0],y[inv,1])
    return y,score[A].max(),score[~A].min()

def mat():
    a=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    b=(a+dag(a))/2
    return b-np.trace(b)/3*np.eye(3)
H=[mat() for _ in range(4)]+[np.zeros((3,3))]
pairs=np.array(list(permutations(range(5),2)))[rng.permutation(20)]
i,j=pairs.T
print('e, largest matching-pair rejection, smallest nonmatch rejection. Powers through ceil(16/e).')
for n in (512,1024,2048,4096,8192):
    ds=np.array([wave(a,1/n) for a in H])
    U,V=ds[i]@dag(ds[j]),dag(ds[j])@ds[i]
    a,s,t=graph(U,1/n)
    b,_,_=graph(V,1/n)
    assert np.array_equal(a,b)
    def consistent(p):
        return len(set(zip(a[:,0],p[:,0]))|set(zip(a[:,1],p[:,1])))==5
    assert consistent(pairs)!=consistent(pairs[:,::-1])
    print('%.8f %.8f %.8f'%(1/n,s,t))
print('Both orientations yield the same graph, recovered up to a permutation and one global reversal.')
