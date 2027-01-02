"""Joint readout checks. Exact counts, binomial sums and finite matrices."""
from functools import lru_cache
from math import sqrt,pi
import numpy as np
from numpy.polynomial.hermite import hermgauss
if not __debug__:raise RuntimeError('Enable assertions')
@lru_cache(maxsize=None)
def moment(w):
    if not w:return 1
    return sum(moment(w[1:i])*moment(w[i+1:]) for i in range(1,len(w),2) if w[i]==w[0])
def times(p,q): return [(x+y,a*b) for x,a in p for y,b in q]
def brackets(p,q):return times(p,q)+[(x,-a) for x,a in times(q,p)]
def squared(p):return sum(a*b*moment(x[::-1]+y) for x,a in p for y,b in p)
X=[('x',1)]; Y=[('y',1)]
D=brackets(X,Y)
ans=[squared(D),squared(times(D,D)),squared(brackets(X,D)),squared(brackets(Y,D))]
assert ans==[2,10,10,10]
print('Free inputs: v, fourth, dx squared, dy squared',*ans)

def binomial(n):
    # k plus signs among n-1 spins. Include the omitted sign as plus.
    # Symmetry handles the omitted minus. Normalize before use.
    k0=(n-1)//2
    kmax=min(n-1,k0+int(10*sqrt(n))+4)
    kmin=max(0,n-1-kmax)
    k=np.arange(kmin,kmax+1,dtype=float)
    w=np.ones(len(k)); left=k[k<k0][::-1];right=k[k>k0]
    w[:len(left)]=np.cumprod((left+1)/(n-1-left))[::-1]
    w[len(left)+1:]=np.cumprod((n-right)/right)
    w/=w.sum()
    t=-2*(2*k-n+2)/sqrt(n)
    u=t+4/sqrt(n)
    assert abs(w@(t*t)-4)<1e-9 and abs(w@(u*u)-4)<1e-9
    return t,u,w
def bounds(n,delta):
    t,u,w=binomial(n)
    H=lambda z:np.clip(z/delta,-1,1)
    linear=sqrt(w@((H(t)-H(u))**2))
    rhs=w@(t*H(t))/sqrt(n)
    lo=(sqrt(linear**2+2*rhs)-linear)/2
    s=np.maximum(abs(t),delta)/2; h=np.maximum(abs(u),delta)/2
    overlap=np.sqrt(2*np.sqrt(s*h)/(s+h))
    a2=w@s/sqrt(n)+2*(1-w@overlap)
    b2=2*(1-w@(overlap*np.exp(-1/(sqrt(n)*(s+h)))))
    # The T-dependent isometry changes the output second moment of B.
    b2+=w@((t*t/4-1)*(-np.expm1(-2/(sqrt(n)*s)))/2)
    assert lo>0 and lo<=max(a2,b2)**.5+1e-11
    return lo,a2,b2
def finite(n,delta):
    # Read Q by differentiating the Fourier wavefunction, read B sharply.
    x=np.array([[0,1],[1,0]],complex)
    y=np.array([[0,-1j],[1j,0]])
    def total(one):
        return sum(np.kron(np.eye(2**j),np.kron(one,np.eye(2**(n-1-j))))
                   for j in range(n))/sqrt(n)
    A=total(x); B=total(y)
    T=1j*(A@B-B@A)*sqrt(n)
    assert np.linalg.norm(T-np.diag(np.diag(T)))<1e-12
    s=np.maximum(abs(np.diag(T)),delta)/2
    lam,J=np.linalg.eigh(A)
    ea=eb=norm=0.
    pts,weights=hermgauss(140)
    f=sqrt(2*min(s))
    for z,w in zip(pts,weights):
        p=z/f
        U=(J*np.exp(-1j*n**.25*lam*p))@J.conj().T
        phi=(2*s/pi)**.25*np.exp(-s*p**2)
        M=U*phi
        RA=A@M-M@A-2j*n**(-.25)*p*M*s
        RB=B@M-M@B
        scale=w*np.exp(z*z)/(f*2**n)
        ea+=scale*np.linalg.norm(RA)**2;eb+=scale*np.linalg.norm(RB)**2
        norm+=scale*np.linalg.norm(M)**2
    assert abs(norm-1)<5e-10
    assert np.allclose([ea,eb],bounds(n,delta)[1:],atol=5e-10,rtol=0)
for n in range(1,6):
    for delta in (1.25,2.5):finite(n,delta)
print('10 independent finite matrix + Gaussian quadrature comparisons passed')
# Rank-one four-phase POVMs with a singlet sector in the two-spin case.
for n in (1,2):
    angles=np.arange(4)*pi/2
    if n==1:
        vecs=np.array([[1,np.exp(1j*p)] for p in angles])/sqrt(2)
        mass=np.full(4,.25)
    else:
        vecs=np.array([[np.exp(-1j*p),1/sqrt(2),1/sqrt(2),np.exp(1j*p)] for p in angles])/sqrt(3)
        vecs=np.vstack([vecs,[0,1/sqrt(2),-1/sqrt(2),0]])
        mass=np.array([3/16]*4+[1/4])
    assert np.allclose((vecs.T*mass)@vecs.conj(),np.eye(2**n)/2**n)
    for P in (np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]])):
        A=P if n==1 else (np.kron(P,np.eye(2))+np.kron(np.eye(2),P))/sqrt(2)
        assert abs(1-mass@np.diag(vecs.conj()@A@vecs.T).real**2-1/(n+1))<1e-12
    lo,a2,b2=bounds(n,n**(-1/8))
    assert lo<=1/sqrt(n+1)<=sqrt(max(a2,b2))
    print('Pauli',n,'exact optimum 1 / sqrt('+str(n+1)+') checked')
print('Pauli X,Y. All entries scaled by n^(1/4). Rounded numerical evaluations.')
print('n            lower     upperA    upperB    upper')
for m in (0,2,4,6,8,10,12,16,20,24,28):
    n=2**m
    lo,a2,b2=bounds(n,n**(-1/8))
    print(f'{n:9d}',*(f'{z*n**.25:10.6f}' for z in [lo,sqrt(a2),sqrt(b2),sqrt(max(a2,b2))]))
print('Pauli limiting coefficient',f'{(2/pi)**.25:.8f}')
print('Unit semicircular pair limiting coefficient',f'{pi**(-.25):.8f}')
print('These are calculations with known operators. No physical measurements.')
