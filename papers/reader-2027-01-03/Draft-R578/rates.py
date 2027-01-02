"""Independent spectral and matrix evaluations, exact rational controls and stress tests."""
from fractions import Fraction as F
import numpy as np
from numpy.linalg import norm,inv,eigvalsh,eigh
rng=np.random.default_rng(40578)
tr=lambda a: np.trace(a).real
norm2=lambda a:norm(a)/np.sqrt(len(a))
def read(B,M):
    Y=np.eye(len(B))-B
    y,U=eigh(Y)
    assert y.min()>0
    D=U.conj().T@M@U
    Fmat=D/np.sqrt(y[:,None]*y[None,:])
    C=eigvalsh(Fmat)
    z=tr(M@M)
    R=(C@C)*np.exp(2*np.log(y).mean())/z
    r=tr(Y@M@Y@M)/z
    A=r*(C@C)/z-1
    t=inv(Y)@M
    assert abs(tr(t@t)-C@C)<1e-8*z
    e=Y@M@Y-r*M
    assert A>=-1e-11 and norm(e)/norm(M) <= y.max()**2*np.sqrt(max(0,A))+1e-7
    return R,A,C
def rand(n):
    U=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (U+U.conj().T)/2
def check(B,M,binary=False):
    n=len(B)
    col=[read(t*B,M) for t in [-1,1]]
    b=norm(B,ord=2)
    kappa=norm2(M)*norm(inv(M),ord=2)
    e=kappa*(1+b)**2*np.sqrt(max(0,*[x[1] for x in col]))
    C=M@B@inv(M)
    q=tr(B@B)/n
    d=norm2(B@B-q*np.eye(n))
    assert norm2(B+C)<=e+1e-6 and d<=(1+b)*e+1e-6
    if binary:
        e=2*(1+b)**3/(1-b)*np.sqrt(max(0,*[x[0]-1 for x in col]))
        assert norm2(B+C)<=e+1e-6 and d<=(1+b)*e+1e-6
    if d<1e-10:
        assert abs((col[0][0]+col[1][0])/2-1-norm(B@M+M@B)**2/(2*(1-q)*norm(M)**2))<1e-10
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1])
Y=1j*X@Z
I=np.eye(2)
kin=[np.kron(X,p) for p in (X,Y,Z)]
M0=np.kron(Z,I)
for j in range(240):
    B=sum(t*p for t,p in zip(rng.normal(size=3),kin))
    B*=rng.uniform(.1,.94)/norm(B,ord=2)
    check(B,M0,True)
    check(B,rand(4))
    mass=np.diag([.5,1.,1.8])
    Bm,Mm=np.kron(B,np.eye(3)),np.kron(M0,mass)
    r,a,v=read(Bm,Mm)
    assert abs(a)+abs(r-1)<1e-11
    assert np.allclose(v,eigvalsh(Mm)/np.sqrt(1-tr(B@B)/4))
    for n in [3,4,7]:
        P=rand(n)
        P-=tr(P)*np.eye(n)/n
        P*=rng.uniform(.01,.95)/norm(P,ord=2)
        check(P,rand(n))
        check(P,np.diag(rng.choice([-1.,1.],size=n)),True)
print("240 multi-mass spectra, 240 binary ideal, 240 perturbed mass and 1440 random dual checks passed")
# One setting passes both moments exactly while the reverse fails.
a,b=F(3,2),F(9,5)
w=[a,1/a,b,1/b]
c=sum(w)/4
y=[x/c for x in w]
assert y[0]*y[1]==y[2]*y[3]==1/c**2 and sum(y)==4
assert (2-y[0])*(2-y[1])!=(2-y[2])*(2-y[3])
B=np.eye(4)-np.diag(np.array(y,float))
M=np.kron(I,X)
r,a,_=read(B,M)
s,t,_=read(-B,M)
assert abs(r-1)+abs(a)<1e-12 and s>1.001 and t>0
print("One tilt passes, reversed R and dual excess:",f"{s:.8f}",f"{t:.8f}")
# Singular clock. Its launched subspace reaches the full space under B.
B=np.kron(np.diag([-1.,0.,1.]),I)
M=np.kron(np.ones((3,3))/3,Z)
assert np.linalg.matrix_rank(np.hstack([M,B@M,B@B@M]))==6
r,a,v=read(B/2,M)
assert np.count_nonzero(abs(v)>1e-8)==2 and abs(v[0]+v[-1])<1e-12
assert abs(r-1)>.01 and a>.001
print("Reachable singular example, |nonzero rates| equal, volume R and dual excess:",f"{r:.8f}",f"{a:.8f}")
# The dual statistic alone misses a completely dark massless block.
B=np.diag([.2,-.2,.8,-.8])
M=np.kron(np.diag([1.,0.]),X)
r,a,_=read(B,M)
assert abs(a)<1e-12 and abs(r-1)>.1
print("Disconnected massless block, dual passes, R =",f"{r:.8f}")
# A signed spatial score with a mass pulse and a fourth kinetic alternative.
A,B,C=kin
chi=-1j*A@B@C
g=eigh(chi)[1][:,-1]
T=lambda h:np.vdot(C@h,A@B@h).imag
assert abs(T(g)-1)<1e-12
for L in kin:assert abs(T(L@g)-1)<1e-12
assert abs(T(M0@g)+1)<1e-12
print("Signed score +1 on three axes, -1 on a fourth or normalized mass pulse")
