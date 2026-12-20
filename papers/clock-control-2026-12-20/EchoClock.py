"""An autonomous two-lab controlled phase. Exact weights and independent time evolution."""
from math import comb, pi, sqrt, factorial
from fractions import Fraction as Q
import numpy as np

if not __debug__:
    raise SystemExit("Run Python with assertions enabled.")


def act(n,j,a,b,k):
    # Internal marker k. The two A edges are X^a and the B edge is Z^b.
    if j in (1,n):
        return k^a,1
    if j==n//2:
        return k,(-1)**(b*k)
    return k,1


def step(n,a,b,v):
    y=[n*z for z in v]
    for j in range(1,n+1):
        for k in (0,1):
            h,z=act(n,j,a,b,k)
            i,l=2*(j-1)+k,2*j+h
            y[l]+=z*j*v[i]
            y[i]+=z*(n+1-j)*v[l]
    return y


def moments(n,a,b):
    q=(-1)**(a*b)
    v=[0]*(2*n+2)
    v[0]=v[2*n]=1
    p=[Q(comb(n,j)*(1+q*(-1)**j),2**n) for j in range(n+1)]
    assert sum(p)==1
    out=[]
    for k in range(2*n+3):
        # Energy unit hbar Omega. Spectrum indexed by j with energy 2j.
        m=Q(v[0]+v[2*n],2)
        assert m==sum(c*(2*j)**k for j,c in enumerate(p))
        out.append(m)
        v=step(n,a,b,v)
    return out


def direct(n,offset):
    # Construct all four hopping Hamiltonians without the change of basis.
    cols=[]
    for a,b in [(0,0),(0,1),(1,0),(1,1)]:
        k0=np.zeros(2*n+2)
        k0[0]=k0[2*n]=1/sqrt(2)
        H=n*np.eye(2*n+2)
        for j in range(1,n+1):
            for k in (0,1):
                h,z=act(n,j,a,b,k)
                i,l=2*(j-1)+k,2*j+h
                H[i,l]=H[l,i]=sqrt(j*(n+1-j))*z
        e,V=np.linalg.eigh(H)
        assert np.max(abs(e-2*np.repeat(np.arange(n+1),2)))<1e-10
        def evolve(t):
            return V@(np.exp(-1j*e*t)*(V.T@k0))
        q=(-1)**(a*b)
        mid=evolve(pi/4)
        for j in range(n+1):
            target=comb(n,j)*(1+q*(-1)**(n//2+j))/2**n
            assert abs(np.linalg.norm(mid[2*j:2*j+2])**2-target)<1e-11
        assert np.linalg.norm(evolve(pi/2)-q*k0)<1e-10
        assert np.linalg.norm(evolve(pi)-k0)<1e-10
        cols.append(evolve(pi/2+offset))
    # Trace out the clock and internal marker.
    cols=np.array(cols)
    rho=cols@cols.conj().T/4
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    score=np.trace(rho@(np.kron(X,Z)+np.kron(Z,X))).real*sqrt(2)
    assert score>=2*sqrt(2)*(1-2*n*offset**2)-1e-10
    return score


def mark():
    for i in range(101):
        c=Q(i,100)
        # Corrected XZ and ZX means when the whole-spectrum sign is copied.
        q=[1,1,1,-1]
        rho=[[Q(a*b,4)*(1 if a==b else c) for a in q] for b in q]
        A=sum((-1)**(i%2)*rho[i][i^2] for i in range(4))
        B=sum((-1)**(i//2)*rho[i][i^1] for i in range(4))
        assert A==B==(1+c)/2
    print("101 energy-sign record overlaps, both corrected correlations exact.")


if __name__=="__main__":
    print("n   first unequal moment   ideal score   score at Omega dt = 0.35/sqrt(n)")
    for n in (4,6,8,10,12,16,24,32):
        u=moments(n,0,0)
        v=moments(n,1,1)
        assert u==moments(n,1,0)==moments(n,0,1)
        assert u[:n]==v[:n] and u[n]-v[n]==2*factorial(n)
        assert u[1]==n and u[2]-n*n==n
        print(f"{n:2}  {n:3}                    {direct(n,0):.8f}    {direct(n,.35/sqrt(n)):.8f}")
    mark()
