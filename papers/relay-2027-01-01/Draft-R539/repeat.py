"""Finite checks of the repeated evidence theorem and its two exclusions."""
from itertools import product
from fractions import Fraction as F
import numpy as np

def check(a,b):
    np.testing.assert_allclose(a,b,atol=1e-11,rtol=0)

def source(gaps,S):
    D={a-b for a in S for b in S}
    charges={0:min(S)}
    for d in D:
        if d>0:
            charges[-d]=min(a for a in S if a+d in S)
            charges[d]=charges[-d]+d
    L=max(S)-min(S)
    N=2**len(gaps)
    H=A=0
    X=np.zeros((N,N))
    survive=np.zeros(N)
    out={}
    active=set()
    for i,x in enumerate(product([0,1],repeat=len(gaps))):
        d=0
        trace=[]
        valid=True
        for j,(u,c) in enumerate(zip(x,gaps)):
            z=d+c*(2*u-1)
            if valid and z in D:
                a=L+charges[d]+c*u-charges[z]
                assert 0<=a<=2*L+c
                trace.append((a,u^x[0]))
            else:
                valid=False
            d=z
        if d==0:
            H+=1
            X[i,N-1-i]=1
            if valid:
                A+=1
                survive[i]=1
                out[i]=tuple(trace)
                assert (tuple(trace),x[0]) not in active
                active.add((tuple(trace),x[0]))
    assert all(out[i]==out[N-1-i] for i in out)
    return A,H,X,survive

num=0
for mask in range(32):
    charges=[0]+[i+1 for i in range(5) if (mask>>i)&1]
    for gaps in [(1,)*n for n in [2,4,6,8]]+[(1,2,2,2,3),(2,3,1),(1,3,2,2)]:
        A,H,X,s=source(gaps,charges)
        if len(set(gaps))==1:
            D={a-b for a in charges for b in charges}
            w=next(u for u in range(1,7) if u not in D)-1
            assert A==source(gaps,list(range(w+1)))[0]
        num+=1
print(num,"spectrum and tape choices checked for matching spent energy, labels and reversible good branches.")

def power(r,n):
    a=np.ones((1,1))
    for _ in range(n):a=np.kron(a,r)
    return a
def success(a,b):
    return .5+.25*abs(np.linalg.eigvalsh(a-b)).sum()
for n,w,blocks in [(2,0,2),(2,1,2),(2,1,3),(4,1,2),(4,2,2)]:
    S=list(range(w+1))
    N=2**n
    A,H,X,s=source([1]*n,S)
    p=A/N
    proj=np.diag(s)
    mask=np.eye(N)-proj
    independent=[]
    shared=[]
    for sign in [-1,1]:
        rho=(np.eye(N)+sign*X)/N
        assert np.linalg.matrix_rank(rho)==N-H//2
        yes=proj@rho@proj
        other=mask@rho@mask
        check(yes+other,rho)
        check(np.trace(yes),p)
        # Erase only the forbidden off-diagonal entries, as in the proof.
        restricted=np.diag(np.diag(other))
        independent.append(power(yes+restricted,blocks))
        same=power(restricted/(1-p),blocks)*(1-p)
        if p:same+=power(yes/p,blocks)*p
        shared.append(same)
    p1,p2=success(*independent),success(*shared)
    check(p1,1-(1-p)**blocks/2)
    check(p2,.5+p/2)
    print("n",n,"W",w,"tapes",blocks,"independent %.8f common flag %.8f"%(p1,p2))

classical=np.diag([.5,0,0,.5])
both=np.kron(classical,classical)
for sign in [1,-1]:
    ket=np.array([0,1,sign,0])/np.sqrt(2)
    cat=np.outer(ket,ket)
    tapes=(both+np.kron(cat,cat))/2 if sign==1 else (np.kron(cat,classical)+np.kron(classical,cat))/2
    for i in [0,1]:
        check(np.trace(tapes.reshape(4,4,4,4),axis1=i,axis2=i+2),(cat+classical)/2)
    flag=np.array([0,1,1,0])
    check(np.diag(tapes)@(flag[:,None]==flag[None,:]).ravel(),float(sign==1))
print("Correlated control. Width zero gives exactly 1 with the same individual marginals, versus 1/2 independently.")
p=F(54,256)
for r in [1,3,6,12,13]:
    hit=1-(1-p)**r/2
    print("Eight records. Tapes",r,"independent %.8f common flag %.8f"%(hit,(1+p)/2))
    assert (hit>F(975,1000))==(r>=13)
