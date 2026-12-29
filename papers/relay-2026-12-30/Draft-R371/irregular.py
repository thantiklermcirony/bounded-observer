"""Independent checks of the static and band equations, including complex terms.
This script uses small full Hilbert spaces. The large example is an inequality.
"""
from itertools import combinations
from math import sqrt
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigvalsh, eigh, expm, null_space, solve, norm
rng=np.random.default_rng(239371)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
def axis(P,k,n):
    return np.kron(np.kron(np.eye(1<<k),P),np.eye(1<<(n-k-1)))
def op(A):
    return max(abs(eigvalsh(A)))
def centered(A):
    return A-np.diag(A.sum(axis=1))
def model(n):
    adj=[(i,i+1) for i in range(n-1)]
    for i,j in combinations(range(n),2):
        if j-i>=2 and rng.random()<.16:adj.append((i,j))
    dist=np.where(np.eye(n)>0,0.,np.inf)
    K=np.zeros((n,n))
    for i,j in adj:
        dist[i,j]=dist[j,i]=1.
        K[i,j]=K[j,i]=-rng.uniform(.6,1.7)
    K=centered(K)
    for i in range(n): dist=np.minimum(dist,dist[:,[i]]+dist[[i],:])
    sites=np.array([[axis(P,k,n) for P in (X,Y,Z)] for k in range(n)])
    N=np.zeros((n,1<<n,1<<n),complex)
    for i in range(n):
        N[i]=np.tensordot(rng.normal(size=3),sites[i],axes=1)
    for i,j in adj:
        a=rng.normal(size=(3,3))*.21
        edge=sum(a[b,c]*(sites[i,b]@sites[j,c]) for b,c in np.ndindex(3,3))
        share=rng.uniform(-.5,1.5)
        N[i]+=edge*share
        N[j]+=edge*(1-share)
    H=sum(N)
    E,W=eigh(H)
    omega=E[1:]-E[0]
    v=W[:,0]
    mu=np.real(v.conj()@N@v)
    N-=mu[:,None,None]*np.eye(1<<n)
    H=sum(N)
    Q=v.conj()@N@W[:,1:]
    chi=2*((Q/omega)@Q.T.conj()).real
    assert np.max(abs(chi.sum(axis=0)))<1e-10
    P=null_space(np.ones((1,n)))
    bare=P.T@K@P
    alpha0=eigvalsh(P.T@chi@P,bare)[-1]
    # Scale K, recording that a stability margin is imposed.
    K*=alpha0/.65
    bare=P.T@K@P
    R=P.T@chi@P
    assert abs(eigvalsh(R,bare)[-1]-.65)<1e-10
    s=np.eye(n)[0]-np.eye(n)[-1]
    loads=P.T@s
    x=P@solve(bare-R,loads)
    eff=loads@solve(bare,loads)
    assert s@x>=eff-1e-10
    assert norm((K-chi)@x-s)<1e-9
    f=(dist[0]<=int(dist[0,-1]/2)).astype(float)
    f[-1]=0
    assert abs(f@(K-chi)@x-1)<1e-9
    # Finite difference about the actual ground state, and a forward pulse.
    r=rng.normal(size=n)
    r/=norm(r)
    G=np.tensordot(r,N,axes=1)
    eps=2e-6*min(1.,omega[0]/op(G))
    def loaded(t):
        w=eigh(H-t*G,subset_by_index=[0,0])[1][:,0]
        return (w.conj()@N@w).real
    assert norm((loaded(eps)-loaded(-eps))/(2*eps)-chi@r)<1e-6*(1+norm(chi@r))
    t=.173
    flow=expm(-1j*t*H)
    A=flow.conj().T@N@flow
    pulse=(1j*(v.conj()@((A@G)-(G@A))@v)).real
    def after(t):
        w=flow@expm(1j*t*G)@v
        return (w.conj()@N@w).real
    assert norm((after(eps)-after(-eps))/(2*eps)-pulse)<3e-6
    C=np.empty((n,n))
    for j,D in enumerate(N):
        C[:,j]=(1j*(v.conj()@((A@D)-(D@A))@v)).real
    assert norm((C+C.T)/2-2*((Q*np.sin(t*omega))@Q.T.conj()).real)<1e-9
    # Tail norm in stiffness coordinates, independent of choice of f and x.
    for k in (1,2,5,10):
        phi=np.exp(2j*omega/omega[0])*np.sinc(2*omega/omega[0]/np.pi)
        M=2*((Q*((1-(phi**k).real)/omega))@Q.T.conj()).real
        assert max(abs(eigvalsh(P.T@(chi-M)@P,bare)))<=.65*2**(-k)+1e-9
        for width in (1,2,n):
            ML=centered(np.where(dist<=width,M,0.))
            est=f@(K-ML)@x
            table=sum((K[i,j]-ML[i,j])*(-1)*(f[i]-f[j])*(x[i]-x[j])
                      for i,j in combinations(range(n),2) if dist[i,j]<=width)
            assert abs(est-table)<1e-9
            tail=max(abs(eigvalsh(P.T@(M-ML)@P,bare)))
            err=(.65*2**(-k)+tail)*sqrt(f@K@f*eff)/.35
            assert abs(est-1)<=err+1e-9
for n in (3,4,5,6):
    for trial in range(12):model(n)
print("48 seeded complex qubit networks, 3 through 6 sites, supplied stability alpha = .65.")
print("All ground derivatives, forward kicks and symmetrized responses agreed.")
print("192 full-matrix filter bounds, 576 recalibrated band estimates within computed bounds.")
# Check a non-vacuous instance of the general bound by exact rational inequalities.
# e < 2.7183 from Taylor series and a geometric tail, no floating point exponentials.
import math
e_upper=sum(F(1,math.factorial(j)) for j in range(11))+F(12,11*math.factorial(11))
assert e_upper<F(27183,10000)
L=3248
assert 4*e_upper*F(16,3)*56<L
rel=2*317*(F(1,2**15)+F(4,3)*F(L*L+4*L+6,2**L))
assert 317**2>100000 and rel<F(194,10000)
print("100000 links, 14 durations, 3248-link width: general relative bound < 1.94%.")
print("Analytic check only. No simulation of a 100000-spin Hilbert space.")
