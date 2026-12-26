"""Finite memory arms. Exact matrix evolution and a check of the infinite-line measure."""
from math import sqrt, pi
import numpy as np

def chain(sites,delta):
    J = np.zeros((sites,sites))
    i = np.arange(sites-1)
    J[i,i+1] = J[i+1,i] = 1.
    J[1,2] = J[2,1] = np.hypot(1.,delta)
    return J

def pair(L,delta):
    A = np.zeros((2*L+2,2*L+2))
    A[1,0] = 1.
    for start,k in [(2,1.),(2+L,delta)]:
        A[start,1] = k
        i = np.arange(start,start+L-1)
        A[i+1,i] = 1
    return A+A.T

def evolve(H):
    u,V = np.linalg.eigh(H)
    def op(t,z):
        return V@(np.exp(-1j*t*u)*(V.T@z))
    return op

def mass(z):
    return float(np.vdot(z,z).real)

def check(L,delta):
    H = pair(L,delta)
    K = chain(L+2,delta)
    full = evolve(H)
    bright = evolve(K)
    ref = evolve(chain(L,0))
    f = 1/(1+delta**2)
    low = 1.
    worst = 0.
    for s in (2.,4.,8.,12.,16.):
        psi = full(s,np.eye(len(H))[0])
        b = bright(s,np.eye(len(K))[0])
        np.testing.assert_allclose(psi[:2],b[:2],atol=1e-12)
        np.testing.assert_allclose(psi[2:2+L],sqrt(f)*b[2:],atol=1e-12)
        np.testing.assert_allclose(psi[2+L:],delta*psi[2:2+L],atol=1e-12)
        for t in (s,s+2,s+7,s+15):
            phi = full(t,np.eye(len(H))[0])
            diff = np.linalg.norm(ref(t-s,b[2:])-phi[2:2+L]/sqrt(f))
            for sl,h in [(slice(2,L+2),f),(slice(L+2,None),delta**2*f)]:
                if h==0:continue
                z = np.zeros_like(psi)
                z[sl]=psi[sl]
                assert abs(mass(z)-h*mass(psi[2:]))<1.e-12
                y = full(t-s,z)
                w = np.zeros_like(phi)
                w[sl] = phi[sl]
                upper = h*(np.linalg.norm(psi[:2])+np.linalg.norm(phi[:2]))+sqrt(h*(1-h))*diff
                assert np.linalg.norm(y-w) <= upper+1.e-12
                miss = 1-mass(y[sl])/mass(z)
                assert -1e-11<=miss<=1+1.e-11
                if s>=8:
                    low=min(low,mass(psi[2:]))
                    worst=max(worst,miss)
    return low,worst

# Density tested against finite matrices up to times long before a return.
ang = (np.arange(16384)+.5)*pi/16384
m = np.exp(-1j*ang)
energy = 2*np.cos(ang)
for delta in (0.,.02,.125,-.3,.5):
    d = delta**2
    weights = 2*(1+d)*np.sin(ang)**2 / len(ang) / abs(1-d*(m**2+m**4))**2
    assert abs(sum(weights)-1)<1.e-11
    K = chain(180,delta)
    E = evolve(K)
    for t in (.1,1.,5.,10.,25.,40.,60.):
        q = E(t,np.eye(len(K))[0])
        waves = weights*np.exp(-1j*t*energy)
        assert abs(q[0]-waves.sum())<1.e-12
        assert abs(q[1]-waves@energy)<1.e-12
        assert abs(q[0])*t<=23 and abs(q[1])*t<=47
    low,worst = check(96,delta)
    assert low>.99 and worst<.01
    print("d=%7.5f. Sampled yield >= %.7f. Worst conditional change %.7f."%(d,low,worst))
# An end state binds at large coupling. Test nonzero continuum deficit.
d = 1.
cont = (2*(1+d)*np.sin(ang)**2 / len(ang) / abs(1-d*(m**2+m**4))**2).sum()
K=chain(180,1.)
vals,V=np.linalg.eigh(K)
out = V[0,abs(vals)>2]**2
assert len(out)==2 and abs(sum(out)+cont-1)<1.e-11
print("Strong coupling control. Weight outside the band %.7f."%sum(out))
s = 10.**6
err = 1e-12
a = 53/s+err
b = 75/sqrt(s)+2*err
assert 1-a*a>.99999999 and (2*a+b)**2/(1-a*a)<.0057
print("Uniform conservative bound from time 1,000,000. Yield > 0.99999999, change < 0.0057.")

# Two separate blank three-state registers. Test the dressed arm entrances
# on the full tensor product, including sectors unreachable from the blank.
L=12
shift=np.roll(np.eye(3),1,axis=0)
for delta in (-.45,.2,.5):
    H=pair(L,delta)
    U=np.kron(H,np.eye(9))
    code = [0,0]+[4]*L+[8]*L
    embed=np.eye(len(U))[:,9*np.arange(len(H))+code]
    for offset,power in ((2,1),(L+2,2)):
        step=np.linalg.matrix_power(shift,power)
        R=np.kron(step,step)
        sl=slice(9*offset,9*offset+9)
        U[sl,9:18]=H[offset,1]*R
        U[9:18,sl]=H[offset,1]*R.T
    assert np.array_equal(U@embed,embed@H)
    ev=evolve(U)
    for t in (1.8,3.25,5.5):
        psi = ev(t,embed[:,0])
        np.testing.assert_allclose(psi,embed@evolve(H)(t,np.eye(len(H))[0]),atol=1e-11)
        for outcome in (0,1,2):
            first=np.arange(len(U))//3%3==outcome
            second=np.arange(len(U))%3==outcome
            post=psi*first
            assert mass(psi*(first!=second))<1e-20
            later=ev(1.25,post)
            reduced=embed.T@post
            target=embed@evolve(H)(1.25,reduced)
            np.testing.assert_allclose(later*second,target*second,atol=1e-11)
print("Two writable records. 3 full register Hamiltonians, 27 project-and-reread checks passed.")
