"""Finite storage. Check state transitions, the pointer and prior stationarity."""
import numpy as np
from math import sqrt

def op(x): return np.outer(x,x.conj())
def dist(a,b):return np.linalg.svd(a-b,compute_uv=False).sum()/2

def one_cycle(tags,prior,steps,erase):
    # This check trains on just one signal and retains its first two levels.
    n=tags.shape[1]
    cap=2+steps*(n-1)
    empty=op(np.eye(cap)[0])
    train=[]
    for x in tags:
        t=np.zeros_like(empty)
        t[:2,:2]=op(x[:2])
        t[0,0]+=x[2:]@x[2:]
        if erase: assert n==3
        train.append(t)
    T=sum(w*t for w,t in zip(prior,train))
    # In three dimensions the sign is on level 2, erased by this operation.
    assert all(np.allclose(t,T) for t in train)==erase
    assert np.allclose(abs(tags[0]),abs(tags[1]))
    # Residual signal labels are degenerate. The storage shifts by i.
    F=op(tags[0])
    assert np.allclose(F@F,F)
    states=[empty,T]
    contrasts=[]
    for j in range(steps):
        m=2+j*(n-1)
        W=np.zeros((n*cap,n*m))
        for i in range(n):
            for k in range(m):
                W[i*cap+k+i,i*m+k]=1
        assert np.allclose(W.T@W,np.eye(n*m))
        assert np.allclose(np.tile(np.arange(cap),n)[:,None]*W,
                           W*np.add.outer(np.arange(n),np.arange(m)).flatten())
        R=states[-1]
        assert np.allclose(R[m:],0)
        ref=[];p=[]
        for x in tags:
            Y=W@np.kron(op(x),R[:m,:m])@W.T
            pair=Y.reshape(n,cap,n,cap)
            ref.append(np.einsum('ijil->jl',pair))
            p.append(np.trace(F@np.einsum('ijkj->ik',pair)))
        assert np.allclose(*ref)
        contrasts.append(p[0]-p[1])
        # At the last step the token goes to the discarded output.
        if j+1<steps:states.append(ref[0])
    assert np.allclose(contrasts,contrasts[0])
    next0=[train[0]]+states[2:]+[empty]
    next1=[train[1]]+states[2:]+[empty]
    assert len(next0)==len(states)==steps+1
    # Reference is the direct sum of the states with the stage stored.
    assert all(np.allclose(prior[0]*u+prior[1]*v,t) for u,v,t in zip(next0,next1,states[1:]+[empty]))
    individual=dist(train[0],T)/(steps+1)
    assert (individual<1e-13)==erase
    return contrasts[0]*steps/(steps+1),individual

s=np.array([sqrt(3)/4,sqrt(5)/4,1/sqrt(2)])
t=np.array([1.,1.])/sqrt(2)
for x,p,erase,target in [(s,.5,True,5/8*sqrt(15)/16),(t,.75,False,.25)]:
    tags=np.stack([x,x.copy()])
    tags[1,-1]*=-1
    for m in [1,2,5,12,24]:
        d,err=one_cycle(tags,[p,1-p],m,erase)
        assert abs(d-target*m/(m+1))<1e-10
        if m==24:
            print("Signal levels",len(x),"cycle",m+1,"contrast %.8f"%d,
                  "positive-label marginal error %.8f"%err)
print("All ten finite cycles preserve the full prior-average reference.")
print("Only the three-level cycles preserve it separately on each label.")
