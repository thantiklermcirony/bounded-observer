"""R293. Estimate an untouched lamp rate from balanced interventions alone.
The high-rank and low-rank procedures use only the recorded probabilities.
No diagonalization of the actual state is used to choose an orientation.
"""
import numpy as np
from functools import lru_cache
from rank import unitary
from hard import examples,paired

def project(v):
    return np.outer(v,v.conj())

def diag(d,idx):
    return np.diag(np.isin(np.arange(d),list(idx)).astype(complex))

@lru_cache(None)
def frame(d,r):
    assert r<d
    # One reference subset, and d-1 swaps on a spanning tree.
    base=set(range(r))
    items=[diag(d,base)]
    for j in range(r,d):
        items.append(diag(d,(base-{0})|{j}))
    for j in range(1,r):
        items.append(diag(d,(base-{j})|{r}))
    for i in range(d):
        for j in range(i):
            rest=[k for k in range(d) if k not in (i,j)][:r-1]
            for z in (1,1j):
                v=np.zeros(d,complex)
                v[i],v[j]=1,z
                items.append(diag(d,rest)+project(v)/2)
    P=np.array(items)
    H=np.einsum('iab,jba->ij',P,P).real
    D=np.einsum('ij,jab->iab',np.linalg.inv(H),P)
    assert np.max(abs(np.einsum('iab,jba->ij',D,P)-np.eye(d*d)))<5.e-11
    return P,D

def records(V,r,devices,n,rng):
    P,D=frame(V.shape[1],r)
    rows=[]
    for R in P:
        p=paired(V@R@V.conj().T,devices)[0]
        assert np.min(p)>-1.e-11 and abs(p.sum()-1)<1.e-10
        if n:
            p=np.maximum(p,0)
            p=rng.multinomial(n,p/p.sum())/n
        rows.append([p[0]+p[1],(p[0]-p[2])/2])
    return np.einsum('ik,iab->kab',rows,D)

def infer(device,k,n,rng,adaptive):
    m=len(device[0])
    r=m//2
    V=np.eye(m,dtype=complex)
    rho,T=records(V,r,[device],n,rng)
    if 2*k>m and (not adaptive or 4*k>=3*m):
        v=np.linalg.eigh(rho)[1][:,0]
        return np.clip(-m*np.vdot(v,T@v).real,0,1)
    depth=r if 2*k>m else 1
    for j in range(depth):
        if j:
            rho,_=records(V,r,[device],n,rng)
        V=V@np.linalg.eigh(rho)[1][:,:-1]
    G=V.conj().T@T@V
    return np.clip(-m*np.median(np.linalg.eigvalsh(G)),0,1)

def target(device):
    psi,E=device
    return np.vdot(psi.ravel(),E@psi.ravel()).real

def draw(m,k,rng):
    s=rng.random(k)**3
    s/=s.sum()
    v=unitary(m,rng)[:,:k]*np.sqrt(s)
    A=unitary(m*k,rng)[:,:m*k//2]
    return v,A@A.conj().T

if __name__=='__main__':
    rng=np.random.default_rng(293)
    total=0
    for m in (2,4,6,8,10):
        for k in range(1,m):
            for _ in range(3):
                device=draw(m,k,rng)
                for adaptive in (True,False):
                    p=infer(device,k,0,rng,adaptive)
                    assert abs(p-target(device))<2.e-8,(m,k,p,target(device))
                    total+=1
    print(total,'population reconstructions, including complex unknown bases.')
    # One regular finite-sample check. These sample errors do not estimate
    # the minimax exponent. Each setting gets n independent repetitions.
    for k in (2,4,5):
        m=6
        reps=2000
        fixed=adaptive=0.
        for i in range(20):
            device=draw(m,k,rng)
            p=target(device)
            fixed+=abs(p-infer(device,k,reps,rng,False))
            adaptive+=abs(p-infer(device,k,reps,rng,True))
        uses=sum(d*d for d in range(m//2+1,m+1)) if m<2*k and 4*k<3*m else m*m
        assert fixed<=20 and adaptive<=20
        print("m",m,"rank cap",k,"20 finite-sample pairs passed. Runs per design",m*m*reps,uses*reps)
    for m,k in ((6,4),(6,5),(8,6)):
        for device in examples(m,k,.004):
            assert abs(infer(device,k,0,rng,True)-target(device))<1.e-10
    print('Exact recovery of the six near-blind examples.')
