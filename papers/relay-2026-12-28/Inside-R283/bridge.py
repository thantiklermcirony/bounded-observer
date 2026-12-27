"""Finite-horizon pure-output fidelity and its lifetime identity.
Sequential contacts consume one charge, in the raw middle-input model.
"""
import numpy as np
from fractions import Fraction as F
from range import advance, survival
from walk import best

def emit(D,t,j):
    # v[r][a] counts legal paths from a to the chosen final j in r steps
    v=[[int(i==j) for i in range(D+1)]]
    for _ in range(t):v.append(advance(v[-1],1))
    count=sum(v[t])
    state=np.sqrt(np.array(v[t],float)/count)[None,:]
    for r in range(t,0,-1):
        U=np.zeros((4*(D+1),D+1))
        for a in range(D+1):
            if not v[r][a]:continue
            for l,d in enumerate([-1,0,0,1]):
                b=a-d
                if 0<=b<=D:U[l*(D+1)+b,a]=np.sqrt(v[r-1][b]/v[r][a])
        assert np.max(abs(U.T@U-np.diag([int(w>0) for w in v[r]])))<1e-13
        state=(state@U.T).reshape(-1,D+1)
    a=np.full(4**t,j)
    ok=np.ones_like(a,bool)
    for r in range(t):
        a+=np.array([-1,0,0,1])[(np.arange(4**t)//(4**r))%4]
        ok&=(a>=0)&(a<=D)
    assert int(sum(ok))==count
    target=np.zeros_like(state)
    target[ok,j]=1/np.sqrt(count)
    assert np.max(abs(state-target))<1e-13
    assert abs(np.linalg.norm(np.sum(state,axis=0)/2**t)**2-count/4**t)<1e-11
    return F(count,4**t)

def check(D,n):
    c,_,_,h=best(D+1+2*n,n)
    q=survival(D,n)
    a=[1]*(D+1)
    b=[int(i==D//2) for i in range(D+1)]
    f=F(0)
    for t in range(32):
        bestF=F(max(a),4**(n*t))
        assert a[D//2]==max(a) and bestF<=next(q)
        assert f+sum(h[i]*v for i,v in enumerate(b))/4**(n*t)==1/c
        f+=bestF
        a=advance(a,n)
        b=advance(b,n)
    assert f+sum(h[i]*v for i,v in enumerate(b))/4**(n*32)==1/c

if __name__=='__main__':
    tests=0
    for D in range(9):
        for t in range(1,6):
            row=[emit(D,t,j) for j in range(D+1)]
            assert row[D//2]==max(row)
            tests+=len(row)
    print(tests,'preparations checked by explicit reverse path enumeration.')
    for D in range(17):
        for n in [1,2,3,5]:check(D,n)
    print('68 exact reciprocal identities checked with the residual lifetime after each step.')
    print('D=4, one input per step. Horizon, best pure fidelity, allowed count range probability')
    q=survival(4,1)
    v=[1]*5
    for t in range(65):
        y=next(q)
        if t in [0,1,2,3,4,5,8,16,32,64]:
            print(t,f'{max(v)/4**t:.9f}',f'{float(y):.9f}')
        v=advance(v,1)
