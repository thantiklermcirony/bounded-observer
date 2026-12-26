"""A product-state readout of complex moments with all couplings left on."""
import numpy as np
from itertools import product
from functools import reduce
from scipy.linalg import expm
from scipy.integrate import quad_vec
from math import pi
rng=np.random.default_rng(208)
def eq(x,y,tol=3e-11):
    err=np.max(abs(np.array(x)-y))
    assert err<tol,err
def kron(*X):return reduce(np.kron,X)
o,i,f=np.eye(3)
L=np.outer(f,i)
P=L.T@L+L@L.T
Q=L@L.T
Y=np.outer(o,f)+np.outer(f,o)
def slot(b,j,n):return kron(*(b if j==k else np.eye(3) for k in range(n)))
def apparatus(E,B,g,w):
    n=len(B)
    D=np.eye(len(E))
    H=np.kron(np.eye(3**n),np.diag(E))+0j
    for j,b in enumerate(B):
        a=g[j]*np.kron(slot(L,j,n),b)
        H+=a+a.T.conj()+np.kron(slot(2*g[j]*P+w[j]*Q,j,n),D)
    vals,V=np.linalg.eigh(H)
    assert vals.min()>-1e-10
    vacuum=np.eye(len(E))[0]
    start=kron(*([i]*n),vacuum)
    end=kron(*([f]*n),vacuum)
    ref=kron(*([o]*n),vacuum)
    eq(H@ref,0)
    def amp(T):
        return np.vdot(end,V@(np.exp(-1j*T*vals)*(V.conj().T@start)))
    def read(T):
        phases=np.array(list(product([1,1j,-1,-1j],repeat=n)))
        a=np.stack([kron(*[(o+p*i)/np.sqrt(2.) for p in row],vacuum) for row in phases]).T
        a=V@(np.exp(-1j*T*vals)[:,None]*(V.conj().T@a))
        par=np.sum(a.conj()*(kron(*([Y]*n),D)@a),axis=0).real
        assert max(abs(par))<1+1e-12
        return 2**n*np.mean(par*np.prod(phases.conj(),axis=1))
    return amp,read
E=np.array([0.,.6,1.8])
def port():
    x=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    return x/np.linalg.norm(x,2)
a,b=port(),port()
for B in [[a],[a,b],[a,a,b.T.conj()],[b,b.T.conj(),a]]:
    n=len(B)
    k=np.arange(1,n+1)
    A,R=apparatus(E,B,3.**(-k),2.**(-k))
    for t in [.15,1.,2.,4.]:eq(A(t),R(t))
print("16 full phase inversions passed including repeated, reversed and non-Hermitian contacts.")
# Two-time Fourier coefficient computed by integrating the two separate time orders.
w=np.array([.45,.82])
T=2.
def order(u,v,wu,wv):
    # tau of u is earlier in physical time, hence the larger lag.
    def one(z):
        return -np.exp(-1j*wu*z)*np.sum(v[0,:]*u[:,0]*np.exp(-1j*E*z)*
            np.expm1(1j*(E-wv)*z)/(1j*(E-wv)))
    return quad_vec(one,0,T,epsabs=1.e-13)[0]
J=order(a,b,*w)+order(b,a,*w[::-1])
print("Independent Fourier coefficient %.8f %+.8fi"%(J.real,J.imag))
# Remove the scalar shift in the all-active branch. The next eligible paths add two flips.
D=[]
for g in [.1,.05,.025,.0125]:
    A,_=apparatus(E,[a,b],[g,g],w)
    d=abs(np.exp(4j*g*T)*A(T)/g**2-J)
    D.append(d)
    print("g=%.4f absolute coefficient error %.9f"%(g,d))
assert max(np.abs(np.array(D[:-1])/D[1:]-4))<.1
# Small synthetic discrete timing distribution, reconstructed with clock parity data.
grid=np.array([.3,1.2,2.5,3.8])
mass=np.array([.16,.31,.18,.35])
A,R=apparatus(E,[a,b],[1/3,1/9],[.5,.25])
data=np.array([R(t) for t in grid])
def clocks(gaps):
    M=np.exp(-1j*np.outer(gaps,grid))
    q=np.linalg.solve(M,M@mass)
    weighted=np.linalg.solve(M,M@(mass*data))
    eq(q,mass,1.e-7)
    eq(weighted/q,data,1.e-7)
    return np.linalg.cond(M)
print("Known time grid, four unknown weights, condition number %.2f"%clocks([0,.25,.5,.75]))
print("Same grid, gaps divided by 16, condition number %.2f"%clocks(np.arange(4)/64))
# Verify finite numerical interpolation and a diagonal blind direction.
powers=[(j,k) for j in range(4) for k in range(4-j)]
def sample(gapscale):
    return np.array([[3.**(-r*j)*gapscale**(-r*k) for j,k in powers] for r in range(1,11)])
print("Bivariate degree-three sample condition number %.3e"%np.linalg.cond(sample(2.)))
assert np.linalg.matrix_rank(sample(3.),tol=1.e-10)==4
from fractions import Fraction as F
nodes=[F(1,3**j*2**k) for j,k in powers]
assert len(set(nodes))==10
print("Ten distinct monomial rates. Equal scale factors reduce degree-three rank to four.")
# Hilbert reconstruction from a redundant three-level representation.
V=np.stack([np.eye(3)[0],a[:,0],b[:,0]],axis=1)
G=V.conj().T@V
e,U=np.linalg.eigh(G)
W=(U*e**(-.5))@U.conj().T
def recovered(B):return W@V.conj().T@B@V@W
eq(recovered(np.eye(3)),np.eye(3))
for t in [0,.18,.9,2.2]:
    eq(recovered(np.diag(np.exp(-1j*t*E))),expm(-1j*t*recovered(np.diag(E))))
    eq(recovered(a@b),recovered(a)@recovered(b))
print("Gram and three-insertion reconstruction passed. Smallest Gram eigenvalue %.6f"%e.min())
