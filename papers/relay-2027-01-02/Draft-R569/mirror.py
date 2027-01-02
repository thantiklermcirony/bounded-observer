"""Small controls for Mirror.md. No access to an equilibrium sampler."""
from itertools import product
from math import acos,ceil,log2,pi,sin,sqrt,cos
import numpy as np
from scipy.linalg import expm
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(56941)
dag=lambda M:M.conj().T
op=lambda M:np.linalg.norm(M,2)
def close(X,Y,tol=2e-10):
    err=np.linalg.norm(X-Y)
    assert err<=tol,err
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
def family(r,theta):
    shift=np.roll(np.eye(r),1,axis=0)
    clock=np.diag(np.exp(2j*pi*np.arange(r)/r))
    return [np.kron(expm(1j*theta*H),np.eye(r)) for H in [X,Z]]+[
            np.kron(np.eye(2),B) for B in [shift,clock,np.eye(r)]]
def gap(U):
    A=sum(np.kron(v,v.conj()) for v in U)/5
    W=A@dag(A)
    return 1-np.linalg.eigvalsh(W)[-2]
def check_family():
    n=0
    for r in range(1,6):
        for theta in [-pi/2,-.3,-.05,-.01,0.,.01,.05,.3,pi/2]:
            U=family(r,theta);g=gap(U)
            st=sin(theta)**2 if r==1 else min(sin(theta)**2,sin(pi/r)**2)
            assert g+1e-12>=4*st/25
            if not theta:
                phi=np.kron(X,np.eye(r)).ravel()/sqrt(2*r)
                for v in U:close(np.kron(v,v.conj())@phi,phi)
                assert abs(g)<1e-12
            n+=1
    print(n,'two-factor gap bounds checked, including extra fixed vectors at zero angle.')
def exact_clock(Y,J,target,M,r):
    # Explicit clock branches after the reflection and reversal. No spectral reduction.
    powers=[J]
    for _ in range(r*(M-1)):powers.append(Y@powers[-1])
    times=[sum(c) for c in product(range(M),repeat=r)]
    amplitude=sum(powers[t] for t in times)/len(times)
    # Each output branch is Y^{-t}(2 amplitude - Y^t J).
    # Rotate the comparison by Y^t to avoid computing negative powers.
    err=np.vstack([2*amplitude-powers[t]@(np.eye(len(target))+target) for t in times])
    return op(err)/sqrt(len(times))
def run(U):
    q=len(U[0]); n=q*q;I=np.eye(n)
    J=np.kron(np.ones((25,1))/5,I)
    S=np.zeros((25*n,25*n),complex)
    A=sum(np.kron(v,v.conj()) for v in U)/5;W=A@dag(A)
    for i,j in product(range(5),repeat=2):
        v=U[i]@dag(U[j])
        B=np.kron(v,v.conj())
        a,b=(5*j+i)*n,(5*i+j)*n
        S[a:a+n,b:b+n]=B
    close(S,dag(S));close(S@S,np.eye(len(S)))
    close(dag(J)@S@J,W)
    Omega=np.eye(q).ravel()/sqrt(q)
    target=2*np.outer(Omega,Omega)-I
    Y=(2*J@dag(J)-np.eye(len(S)))@S
    close(Y@(J@Omega),J@Omega)
    # The orthogonal complement of the accessible space can have false positives.
    extra=np.linalg.eigvalsh((Y+dag(Y))/2)
    assert sum(extra>1-1e-10)>1
    H=J; prev=I;cur=W
    for k in range(1,11):
        H=Y@H
        close(dag(J)@H,cur)
        prev,cur=cur,2*W@cur-prev
    eig,V=np.linalg.eigh(W)
    g=1-eig[-2]
    assert g>1e-7 and eig[0]>-1e-10
    theta=np.arccos(np.clip(eig[:-1],0,1))
    def error(M,r):
        return 2*max(abs(np.sin(M*theta/2)/(M*np.sin(theta/2))))**r
    for M,r in [(2,1),(3,2),(4,2),(5,3)]:
        close(exact_clock(Y,J,target,M,r),error(M,r))
    slow=V[:,-2];worst=0.;sumerr=0.
    for i,j in product(range(5),repeat=2):
        v=U[i]@dag(U[j])
        e=np.linalg.norm(np.kron(v,v.conj())@slow-slow)
        sumerr+=e*e;worst=max(worst,e)
    close(sumerr,50*g)
    assert worst<=sqrt(50*g)+1e-10
    eps=q**-4
    M=2**ceil(log2(2*sqrt(2/g)))
    r=ceil(log2(2/eps))
    assert error(M,r)<=eps
    print(f'{q:3d} {g:12.8f} {M:5d} {r:4d} {2*r*(M-1):8d} {error(M,r):12.3g} {eps:12.3g}')
check_family()
print('  q          gap     M    r    calls  exact error        limit')
for r in [1,2]:run(family(r,.21))
for q in [3,4]:
    U=[np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0] for j in range(5)]
    run(U)
print('16 explicit multi-clock comparisons and 40 compressed-power identities passed.')
print('Synthetic finite tuples. No equilibrium sample or preparation of the matched input.')
