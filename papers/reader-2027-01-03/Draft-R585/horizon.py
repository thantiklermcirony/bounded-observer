"""Controls for the finite-access bounds in Horizon.md."""
from itertools import product
from math import ceil,log,exp,factorial,comb
import numpy as np

rng=np.random.default_rng(5861)
norm=lambda A:np.linalg.norm(A,ord=2)
def herm(n):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    A=A+A.conj().T
    return A/norm(A)
def gate(n):
    return np.linalg.qr(herm(n))[0]
def phase(H,t):
    w,Q=np.linalg.eigh(H)
    return (Q*np.exp(-1j*t*w))@Q.conj().T

def truncated():
    # System of three spins with control on first. Each segment starts a new frame.
    I=np.eye(2);Id=np.eye(8,dtype=complex)
    count=0
    for _ in range(12):
        H0=np.kron(I,herm(4))
        V=np.kron(herm(4),I)
        H=H0+V
        g=2;k=2
        t=.9/(8*k*g)
        b=6
        seg=phase(H,t)
        C=V.copy()
        for p in range(7):
            assert norm(C)<=g*(2*k*g)**p+1e-11
            C=1j*(H0@C-C@H0)/(p+1)
        for D in range(1,7):
            # Exact Taylor coefficients, e^(iH0*t) e^(-iH*t).
            co=[sum(np.linalg.matrix_power(1j*t*H0,j)@np.linalg.matrix_power(-1j*t*H,d-j)/
                    (factorial(j)*factorial(d-j)) for j in range(d+1)) for d in range(D+1)]
            assert sum(2**j*norm(X) for j,X in enumerate(co))<=exp(4*g*t)+1e-10
            P=[Id]+[0*Id]*D
            U=Id
            free=phase(H0,t)
            for _j in range(b):
                G=np.kron(gate(2),np.eye(4))
                U=seg@G@U
                P=[sum(free@co[i]@G@P[l-i] for i in range(l+1)) for l in range(D+1)]
            err=norm(U-sum(P))
            assert err<=exp(4*g*b*t)/2**D
            count+=1
    print("Chronological expansions and tail checks",count)

def compress(features,weights):
    rows=np.array(features,dtype=float)
    p=weights.copy()
    while np.sum(p>0)>rows.shape[0]:
        idx=np.flatnonzero(p>0)[:rows.shape[0]+1]
        v=np.linalg.svd(rows[:,idx],full_matrices=True)[2][-1]
        z=np.argmax(v/p[idx])
        p[idx]-=p[idx[z]]/v[z]*v
        p[idx[z]]=0.
    assert np.min(p)>-1e-11 and max(abs(rows@(weights-p)))<2e-10
    return p

def diagonal():
    # Stationary eight-spin Ising example. Exact arbitrary-duration
    # one-port outputs are determined by triples, including the end sites.
    n=8
    bits=np.array(list(product([-1.,1.],repeat=n)))
    E=-.36*(bits*np.roll(bits,1,axis=1)).sum(1)+.1*bits.sum(1)
    r=np.exp(-.43*E);r/=sum(r)
    F=np.array([np.ones(len(E)),E]+[np.prod(bits[:,[(i+j)%n for j in subset]],axis=1)
       for i in range(n) for subset in [[0],[0,1],[0,2],[0,1,2]]])
    p=compress(F,r)
    assert abs(E@(r-p))<1e-11
    for j in range(n):
        for triple in product([-1.,1.],repeat=3):
            hit=np.all(bits[:,[(j+i)%n for i in (0,1,2)]]==triple,axis=1)
            assert abs(sum(p[hit])-sum(r[hit]))<1e-11
    work=p@E-np.sort(E)@np.sort(p)[::-1]
    assert work>0
    print("8-spin ring. Nonzero packets",np.sum(p>0),"of",len(E),"triple checks",n*8)
    print("Equal mean. Extractable energy above one unit",work>1.)

def support():
    # Each candidate extension of S is reachable by a neighbor search
    # when every component of S union extension meets S.
    n=11
    checked=0
    for mask in [1,3,0b10001,0b100010001,0b10101010101]:
        h=mask.bit_count()
        seen=set()
        for x in range(1<<n):
            if x&mask!=mask:continue
            queue=[i for i in range(n) if (mask>>i)&1]
            asked=mask;code=[];found=mask
            for i in queue:
                for j in [(i-1)%n,(i+1)%n]:
                    if (asked>>j)&1:continue
                    asked|=1<<j
                    code.append((x>>j)&1)
                    if code[-1]:queue.append(j);found|=1<<j
            if x!=found:continue
            assert tuple(code) not in seen and len(code)<=2*x.bit_count()
            seen.add(tuple(code));checked+=1
    print("Distinct search words on rings",checked)
    for _ in range(200):
        levels=np.sort(rng.random(32))
        p=np.sort(rng.dirichlet(np.ones(32)))[::-1]
        for l in range(6):
            r=2**l
            z=p[:r]/sum(p[:r])
            assert z@levels[:r]<=np.mean(levels[:r])+1e-12
    print("Uniform low-level comparisons",200*6)

if __name__=='__main__':
    truncated();diagonal();support()
