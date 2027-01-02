"""Exact series, sampled schedules and a continuously coupled pointer."""
from itertools import combinations,permutations
from math import factorial,prod,pi
from fractions import Fraction as F
import numpy as np
from chain import path,system,near

def det(M):
    n=len(M)
    total=0
    for p in permutations(range(n)):
        inv=sum(p[i]>p[j] for i,j in combinations(range(n),2))
        total+=(-1)**inv*prod(M[i][p[i]] for i in range(n))
    return total

def first(n):
    # Compute the first nonzero Taylor term of each matrix entry in
    # exp(z(A+2P))-exp(z(A-2P)), with arbitrary integer onsite energies.
    b=list(range(2,n+1))
    A=np.diag(np.arange(n)**2+1)+np.diag(b,-1)+np.diag(b,1)
    P=np.zeros_like(A)
    P[0,0]=2
    plus,minus=(A+P).astype(object),(A-P).astype(object)
    coeff=[[None]*n for _ in range(n)]
    for k in range(1,2*n):
        M=np.linalg.matrix_power(plus,k)-np.linalg.matrix_power(minus,k)
        for i,j in np.ndindex(n,n):
            if coeff[i][j] is None and M[i,j]:
                coeff[i][j]=(k,F(int(M[i,j]),factorial(k)))
    # Every determinant term has the same leading degree. Sum with signs.
    assert {sum(coeff[i][j][0] for i,j in enumerate(p)) for p in permutations(range(n))}=={n*n}
    lead=abs(det([[c for k,c in r] for r in coeff]))
    hilbert=det([[F(1,i+j+1) for i in range(n)] for j in range(n)])
    g=hilbert*prod(F(prod(b[:j]),factorial(j))**2 for j in range(n))
    assert lead==4**n*g and lead>0
    print("chain",n,"power",n*n,"absolute determinant coefficient",str(lead))

def propagator(A,t):
    e,q=np.linalg.eigh(A)
    return (q*np.exp(-1j*t*e))@q.conj().T

def probe(n,t,j):
    A=path(n)
    P=np.zeros_like(A)
    P[0,0]=1
    u,v=propagator(A-2*j*P,t),propagator(A+2*j*P,t)
    ans=np.linalg.det(np.eye(n)-v.conj().T@u)
    H,_=system(A)
    Z=np.diag(1.-2*(np.arange(2**n)%2))
    a,b=propagator(H+j*Z,t),propagator(H-j*Z,t)
    parity=np.diag([(-1.)**k.bit_count() for k in range(2**n)])
    full=np.trace(b.conj().T@a@parity)
    near(full,np.exp(-2j*t*j)*ans)
    return abs(ans)

def pulses(n,ts,rng,budgets=None):
    # Compare a memory retaining all coherence with a succession of
    # differences of freshly initialized single-port channels.
    H,_=system(path(n))
    N=1<<n
    parity=np.diag([(-1.)**k.bit_count() for k in range(N)])
    m=2 if budgets is not None else 3
    lab=np.ones((m,m))/m
    state=np.kron(parity,lab)
    last=0.
    for k,t in enumerate(ts):
        if budgets is None:
            raw=rng.normal(size=(2*m,2*m))+1j*rng.normal(size=(2*m,2*m))
            gate=np.linalg.qr(raw)[0]
        else:
            gate=np.diag(np.exp(-1j*min(budgets[k],pi/4)*np.array([1,-1,-1,1])))
        lab1=gate@np.kron(np.diag([1,-1]),lab)@gate.conj().T
        lab=np.trace(lab1.reshape(2,m,2,m),axis1=0,axis2=2)
        U=np.kron(np.eye(N//2),gate)@np.kron(propagator(H,t-last),np.eye(m))
        state=U@state@U.conj().T
        last=t
    V=np.stack([propagator(path(n),t)[0] for t in ts])
    vol=abs(np.linalg.det(V))**2
    out=np.trace(state.reshape(N,m,N,m),axis1=0,axis2=2)
    near(out,vol*lab)
    if budgets is not None:
        near(.5*sum(abs(np.linalg.eigvalsh(out))),2**(n-1)*vol*prod(np.sin(np.minimum(2*budgets,pi/2))))

def fixed_tests():
    rng=np.random.default_rng(58531)
    for n in range(1,6):
        for j in range(16):
            t=np.arange(n) if j==0 else np.sort(rng.uniform(0,2*n,n))
            if j==1 and n>=2:t[1]=t[0]
            pulses(n,t,rng)
            pulses(n,t,rng,rng.uniform(.15,1,n))
    print("80 coherent memory identities and 80 optimal finite pulse controls")

def main():
    fixed_tests()
    for n in range(1,8):first(n)
    rng=np.random.default_rng(58588)
    for n in range(2,7):
        A=path(n)
        for _ in range(12):
            ts=np.sort(rng.uniform(0,6,10))
            p=rng.uniform(.01,1,10)
            p/=p.sum()
            V=np.stack([propagator(A,t)[0] for t in ts])
            avg=factorial(n)*sum(prod(p[i] for i in x)*abs(np.linalg.det(V[list(x)]))**2 for x in combinations(range(10),n))
            M=V.conj().T@(p[:,None]*V)
            near(avg,factorial(n)*np.linalg.det(M))
            assert np.linalg.det(M).real<=n**(-n)+1.e-13
        for t in [.3,2.,4.25,n]:
            for j in [.03,.1,.35]:probe(n,t,j)
    print("60 weighted schedule identities and 60 full parity traces")
    print("Uniform five-tick contact with alpha = 3/128")
    prev=1.
    for j in [.1,.05,.025,.0125,.00625,.003125]:
        delta=(3/256)*probe(5,5,j)
        ratio=delta/(12*j**5)
        print("strength",j,"distance",f"{delta:.7e}","ratio to 12 J^5",f"{ratio:.7f}")
        assert abs(ratio-1)<prev
        prev=abs(ratio-1)
    assert prev<.0003
    print("Random independent visits sorted within five ticks, mean parity gap",.375*120/5**5)

if __name__=='__main__':main()
