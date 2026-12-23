"""Flux composition, direct-sum gates, harmonic cost and full-root bandwidth."""
import numpy as np
from fractions import Fraction as F
from math import sqrt,pi
from numpy.linalg import norm,eigh

if not __debug__:
    raise RuntimeError('Enable assertions')
P,N=10**90,17393*10**42
A,C=F('.00080594'),F('.00034124')
s=18
assert N*N*A*F('.99')>(F('1.86e44')*F('2.63'))**2
assert N*N*A*F('.99')>F('4.90e44')**2
print('At 99% transfer, band > 1.86e44 at budget 2.63, or budget > 4.90e44 for band one.')

# Strip a common sqrt(C) and keep all coefficients rational.
k=F(N*N,2*s*P)
m,ell=12,F(13,2)
g2=2*ell*k/(3*m*m)
states=set()
for den in (1,2):
    n,u=N//den,m//den
    for i,j in [(2,1),(0,3),(3,0)]:
        state=(n,)*i+(0,)*(3-i)+(j*u,)*3
        assert state not in states
        states.add(state)
        for y in (F(1),F(5,4),F(2)):
            rotor=F(sum(t*t for t in state[:3]),2*s*P)*y**3
            flux=g2*sum(t*t for t in state[3:])*y/(2*ell)
            assert rotor+flux==k*y*(j*j+i*y*y)/den**2
print('Six orthogonal energy labels and 18 exact energy comparisons passed.')

def gate(pair,block):
    q=np.eye(3)
    q[np.ix_(pair,pair)]=block
    return np.kron(q,np.eye(2))

X=np.array([[0.,1.],[1.,0.]])
H=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
tag=np.eye(6)
tag[-2:,-2:]=X
gates=[gate([0,1],H),gate([1,2],X),gate([0,2],H),tag]
for g in gates:
    p=(np.eye(6)-g)/2
    assert norm(p-p.T)<1e-14 and norm(p@p-p)<1e-14
for theta in np.linspace(0,2*pi,49):
    psi=gates[0][:,0].astype(complex)
    psi[2]*=np.exp(-1j*theta)
    for g in gates[1:]:
        psi=g@psi
    assert abs(norm(psi[1::2])**2-np.sin(theta/2)**2)<1e-14
    assert norm(psi[[1,2,3,4]])<1e-14
print('49 ideal four-gate tag comparisons passed.')
for b in range(1,33):
    j=np.arange(2*b)
    x=(2*j+1)*pi/(2*b)
    w=(-1.)**j/(4*b*np.sin(x/2)**2)
    modes=np.arange(-b,b+1)
    assert abs(abs(w).sum()-b)<1e-10
    assert norm(np.exp(1j*modes[:,None]*x)@w-1j*modes)<1e-9
print('Derivative rule verified for degrees 1 through 32 on all modes.')

# Finite examples with time ordering. Take 12 K V = 1, A0 = 1.
def spectral(z):
    return norm(z,2)
rng=np.random.default_rng(47047)
d=11
n=np.arange(d)
offset=n[:,None]-n[None,:]
largest=tail=0.
for b in [1,2,4]:
    for _ in range(20):
        state=np.eye(d,dtype=complex)[:,0]
        budget=0.
        for step in range(5):
            Z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            Z=(Z+Z.conj().T)*(abs(offset)<=b)
            Z=Z/spectral(Z)
            M=(Z+np.eye(d))*rng.uniform(.25,2.)
            assert spectral(M*offset)<=b*spectral(M)+1e-11
            lam,Q=eigh(np.diag(1+rng.random(d))+2*M)
            assert lam.min()>=1
            R=(Q*np.sqrt(lam))@Q.conj().T
            tail=max(tail,norm(R*(abs(offset)>b)))
            assert spectral(R*offset)<=b*spectral(M)+1e-11
            t=rng.uniform(.04,.17)
            state=Q@(np.exp(-1j*t*np.sqrt(lam))*(Q.conj().T@state))
            budget+=b*t*spectral(M)
            assert norm(n*state)<=budget+1e-11
            largest=max(largest,norm(n*state)/budget)
assert tail>1e-4
print('300 full-root steps passed. Largest off-band root norm %.6f, max cost fraction %.6f.'%(tail,largest))

# Keep P in the phase packet unchanged. For every new volume a*V, the
# baseline squared constraint scales by a^2. Rates and energies below are
# dimensionless ratios with their common units stripped.
for d in [1,2,10**10,10**21,10**41,N//2]:
    assert (N//2)%d==0
    a=d*d
    for v in [F(1),F(1,8),F(1,10600**3)]:
        for drive in [F(0),F(1),F(10**9)]:
            base=F(P**2)*(v+v*v)+F(1,s)
            assert a*a*base/(a*v)**2==base/v**2
            assert a*v*drive/(a*a*base)==v*drive/(a*base)
            for half in [1,2]:
                nn=N//(d*half)
                assert (a*a*nn**2)/(a*v)==(N//half)**2/v
assert N//d==2 and a==F('7.562911225e91')
print('Six scale choices checked. Final excitation 2. Volume ratio %.10g, kinetic ratio %.9g.'%
      (float(a),float(F(1,a*a))))
