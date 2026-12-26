"""Independent finite implementations of the conserving gate and clock identities."""
import numpy as np
from scipy.linalg import expm
from math import pi
rng=np.random.default_rng(210)
def close(x,y):
    np.testing.assert_allclose(x,y,rtol=3e-10,atol=3e-10)
def sqrtop(X):
    a,v=np.linalg.eigh(X)
    assert a.min()>-1e-10
    # Exact unit singular value in the t=1 case. Remove roundoff before sqrt.
    a[abs(a)<1e-14]=0.
    return (v*np.sqrt(np.maximum(a,0)))@v.conj().T
def complete(K):
    s,t=K.shape
    return np.block([[sqrtop(np.eye(t)-K.conj().T@K),-K.conj().T],
                     [K,sqrtop(np.eye(s)-K@K.conj().T)]])
U0=expm(-.8j*np.array([[0,1],[1,0]]))
# Three independent output momenta, E^2-p^2=1. Incoming total energy is 4.4.
p=np.array([-.25,0.,.25])
e=np.sqrt(1+p*p)
outE=4.4-e
outP=-p
assert np.all(outE**2-p**2>3.3**2)
# The two nonzero momenta in this coarse illustration have smaller invariant mass.
for t in [0.,.17,.73,1.]:
    v=np.array([.25,.7,.25])
    S=complete((t*v/np.linalg.norm(v))[:,None])
    close(S.T@S,np.eye(4))
    for d in [np.diag(np.r_[4.4,e+outE]),np.diag(np.r_[0.,p+outP])]:
        close(S@d,d@S)
    close(np.sum(S[1:,0]**2),t*t)
    close(S[0,0]**2,1-t*t)
    if t>.1:
        # Removing recoil violates the same momentum check.
        Bad=np.diag(np.r_[0.,p])
        assert np.linalg.norm(S@Bad-Bad@S)>.01
print('Four reversible recoil blocks and three failed no-recoil controls checked.')
# A packet over integer battery energies. Fixed target gap one.
# Each collision in a block of constant total energy has the same target gate.
for L in [8,16,32,64,128]:
    f=np.sin(pi*np.arange(1,L+1)/(L+1))*np.sqrt(2/(L+1))
    f=np.r_[0.,f,0.]
    n=len(f)
    W=np.eye(2*n,dtype=complex)
    for j in range(1,n):
        k=[j,n+j-1]
        W[np.ix_(k,k)]=U0
    en=np.r_[np.arange(n),np.arange(n)+1]
    assert np.max(np.abs(W*(en[:,None]-en)))<1e-14
    x=np.r_[f,np.zeros(n)]
    output=W@x
    desired=np.kron(U0[:,0],f)
    err=np.linalg.norm(output-desired)
    close(err,abs(U0[1,0])*np.sqrt(2-2*np.cos(pi/(L+1))))
    energy=np.arange(n)
    loss=f@(energy*f)-np.sum(abs(output.reshape(2,n))**2*energy)
    close(loss,abs(U0[1,0])**2)
    print('Finite analogue L=%3d   packet error %.7f   energy spent %.7f'%(L,err,loss))
# The following finite modes do not simulate continuum scattering.
for N,n in [(5,2),(13,4),(32,6),(80,6)]:
    h=2*np.eye(N)-np.eye(N,k=1)-np.eye(N,k=-1)
    vals,states=np.linalg.eigh(h)
    mean=np.sum((states[:n,:]**2)*(states[0,:]**2))
    assert mean<=2*n/(N+1)
    # Noncommuting program on a degenerate two-state block.
    gs=[]
    for _ in range(n):
        x=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        gs.append(expm(.2j*(x+x.conj().T)))
    hist=[np.eye(2)]
    H=np.eye(2*N,dtype=complex)*2
    for j in range(1,N):
        U=gs[j-1] if j<=n else np.eye(2)
        hist.append(U@hist[-1])
        H[2*j:2*j+2,2*j-2:2*j]=-U
        H[2*j-2:2*j,2*j:2*j+2]=-U.conj().T
    close(np.linalg.eigvalsh(H),np.repeat(vals,2))
    for t in (.17,1.5,6.7,20.3):
        clock=expm(-1j*t*h)[:,0]
        actual=expm(-1j*t*H)[:,:2].reshape(N,2,2)
        close(actual,clock[:,None,None]*np.stack(hist))
        close(sum(abs(clock[n:])**2),np.linalg.norm(actual[n:,:,0])**2)
    print('Path N=%2d gates=%d   long mean finished %.7f   guaranteed %.7f'%(N,n,1-mean,1-2*n/(N+1)))
# R194 and R210 conditional inequalities.
p=.5
for n in [2,3]:
    eps=p**(n+1)/sum(p**j for j in range(1,n+1))
    close(eps,[1/6,1/14][n-2])
print('Battery threshold examples 1/6 and 1/14 verified.')
