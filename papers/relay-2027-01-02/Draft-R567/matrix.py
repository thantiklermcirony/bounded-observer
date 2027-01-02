"""Local checks for Matrix.md. NumPy with one standard-library exact part.
These are finite identities and controls. No asymptotic ensemble simulation.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def pairings(n):
    def gen(S):
        if not S:
            yield ()
        else:
            for i in range(1,len(S)):
                for p in gen(S[1:i]+S[i+1:]):
                    yield ((S[0],S[i]),)+p
    return gen(tuple(range(n)))

def graph(p):
    n=2*len(p)
    a=list(range(n))
    for i,j in p:
        for u,v in ((i,(j+1)%n), ((i+1)%n,j)):
            x,y=a[u],a[v]
            a=[x if z==y else z for z in a]
    ids={v:i for i,v in enumerate(sorted(set(a)))}
    return len(ids),[(ids[a[i]],ids[a[i+1]]) for i,j in p]

def wick(p,w):
    v,edges=graph(p)
    s=0
    for colors in product(range(len(w)), repeat=v):
        t=1
        for x,y in edges:
            t*=w[colors[x]][colors[y]]
        s+=t
    return F(s,len(w)*6**len(p))

def exact_graphs():
    # All weights here are sixths, including the inhomogeneous control.
    for k in range(1,5):
        n=0
        m=0
        upper=0
        count=0
        for p in pairings(2*k):
            v,edges=graph(p)
            planar=not any(i<u<j<w for i,j in p for u,w in p)
            assert (v==k+1)==planar
            n+=int(planar)
            count+=1
            gun=wick(p,[[3,3],[3,3]])
            assert gun==F(2)**(v-k-1)
            upper+=gun
            y=wick(p,[[0,3,2,1],[3,0,1,2],[2,1,0,3],[1,2,3,0]])
            z=wick(p,[[0,3,1],[3,0,2],[1,2,0]])
            assert 0<=z<=gun and 0<=y<=gun
            if planar:
                assert y==1
            m+=y
        assert n==comb(2*k,k)//(k+1)
        assert count==factorial(2*k)//(2**k*factorial(k))
        if k==2:
            assert m==2
            assert upper==F(9,4)
        print(f"Degree {2*k}: {n}/{count} tree pairings, exact moment {m}, GUE(2) comparison {upper}")

def probe():
    # Independent circular Gaussian off-diagonals, variance 1/(q-1), diagonal zero.
    # Haar probe weights have Dirichlet(1,...,1) law. Compute both moments exactly.
    print("q   spectral m2  spectral m4   probe m2  probe m4")
    for q in (4,16,256,4096):
        h=F(2,q+1)
        h2=F(24*q+4*q*(q-1),q*(q+1)*(q+2)*(q+3))
        u=F(q,q-1)
        probe2=u*(1-h)
        probe4=3*u*u*(1-2*h+h2)
        assert probe2==F(q,q+1)
        assert probe4>=3*probe2**2
        # Only noncrossing pairs survive because the diagonal is zero.
        print(f"{q:4d}     1            2        {float(probe2):.6f}  {float(probe4):.6f}")
    assert 0<3-probe4<F(1,500)

rng=np.random.default_rng(8675309)
dag=lambda x:x.conj().T
# Helmert rows, including the canonical five-to-four normalization.
O=np.zeros((4,5))
for j in range(1,5):
    O[j-1,:j]=1
    O[j-1,j]=-j
    O[j-1]/=np.sqrt(j*(j+1))
assert np.allclose(O@O.T,np.eye(4))

def directions(U,T,Ft,c,t):
    U=U@dag(U[4])
    # Ft includes signed translation (integer counts).
    W=np.eye(len(T),dtype=complex)
    for j,n in enumerate(Ft):
        W=W@np.linalg.matrix_power(U[j],int(n))
    A=dag(W)@T@W
    def back(B):
        V=sum(dag(R)@B@R for R in U)/5
        return sum(R@V@dag(R) for R in U)/5
    Fv=[]
    for j in range(4):
        V=U[(j+1)%4]@U[(j+3)%4]
        z=c[0,j]*A+c[1,j]*U[j]@A@dag(U[j])+c[2,j]*dag(V)@A@V
        r=0
        for k in range(t):
            r+=z
            z=back(z)
        Fv.append(2*r/25)
    return np.einsum('ij,ixy->jxy',O,Fv)

def jacobian(U,Y):
    def triple(i,j,k):
        x=U[i]@dag(U[j])
        return 1j*(Y[i]@x+x@(Y[k]-Y[j]))@U[k]
    return np.stack([triple(i,j,k)-triple(k,j,i) for i,j,k in combinations(range(5),3)])

def residual(U):
    return np.stack([U[i]@dag(U[j])@U[k]-U[k]@dag(U[j])@U[i]
                     for i,j,k in combinations(range(5),3)])

def symbols(θ,t):
    z=np.exp(1j*θ)
    v=np.sqrt(5)*O@z
    H=(25-abs(sum(z))**2)*np.eye(4)-np.outer(v,v.conj())
    ct=(4/25)*sum((abs(sum(z)/5)**2)**j for j in range(t))
    def test(Ft,c):
        x=z[:4]
        return np.exp(-1j*θ[:4]@Ft)*(c[0]+c[1]*x+c[2]*np.conj(np.roll(x,-1)*np.roll(x,-3)))
    return lambda f,g:np.vdot(test(*f),H@test(*g))*ct**2/4

def basis(q):
    for i in range(q):
        E=np.zeros((q,q),complex); E[i,i]=1
        yield E
    for i,j in combinations(range(q),2):
        E=np.zeros((q,q),complex); E[i,j]=1/np.sqrt(2)
        yield E+dag(E)
        yield 1j*(E-dag(E))

def scales(q,t):
    angles=rng.normal(size=(q,5)); angles[:,4]=0
    U=np.stack([np.diag(np.exp(1j*x)) for x in angles.T])
    f=(np.array([0,0,0,0]),rng.normal(size=(3,4)))
    g=(np.array([1,-2,1,1]),rng.normal(size=(3,4)))
    E=list(basis(q))
    raw=lambda h:np.stack([jacobian(U,directions(U,T,*h,t)).flatten() for T in E])
    R,H=raw(f),raw(g)
    A=(R.conj()@H.T).real
    s=np.array([[symbols(a-b,t)(f,g) for b in angles] for a in angles])
    B=np.einsum("ixy,xy,jxy->ij",np.conj(E),s,E)
    assert np.max(abs(A-B))<1e-11
    assert np.max(abs(s-s.conj().T))<1e-11
    # Oriented real Gaussian cross-covariance of matrix entries.
    X=np.einsum("ixy,ij,jzw->xyzw",E,A,E)
    P=np.zeros_like(X)
    for i,j in product(range(q),repeat=2):
        P[i,j,j,i]=s[i,j]
    assert np.max(abs(X-P))<1e-11
    assert np.max(abs(s.imag))>1e-6
    # Moving-direction error in the Haar integration-by-parts step.
    for x in range(5):
        R=rng.normal(size=(q,q))+1j*rng.normal(size=(q,q))
        U[x]=np.linalg.qr(R)[0]
    F=directions(U,E[0],*f,t)
    eig=[np.linalg.eigh(X) for X in F]
    def move(r):
        return np.stack([(v*np.exp(1j*r*w))@dag(v) for w,v in eig])@U
    def d(U):
        return jacobian(U,directions(U,E[-1],*g,t))
    x=1e-5
    U1,U2=move(x),move(-x)
    g1,g2=d(U1),d(U2)
    lhs=np.vdot(residual(U1),g1).real-np.vdot(residual(U2),g2).real
    correction=np.vdot(residual(U),g1-g2).real/(2*x)
    rhs=np.vdot(jacobian(U,F),d(U)).real+correction
    assert abs(lhs/(2*x)-rhs)<1e-8
    return q**4

if __name__=="__main__":
    exact_graphs()
    probe()
    n=sum(scales(q,t) for q in (3,4,5) for t in (1,2,5))
    print(n,"oriented covariance entries matched the real-Jacobian calculation.")
    print("Nine noncommuting mixed-derivative checks passed.")
    print("No large equilibrium sample was drawn.")
