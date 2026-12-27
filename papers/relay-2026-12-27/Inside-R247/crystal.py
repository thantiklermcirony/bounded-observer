"""A single-site displacement in the exactly invariant one-radiation sector.
The small oscillator calculation truncates vibrational populations.
Large sizes use the projected dynamics and rigorous error envelope only.
"""
import os
for var in ["OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"]:os.environ[var]="1"
import numpy as np
import math
from scipy.linalg import expm,eigh,eigvalsh
pi=math.pi
k=1.

def modes(L):
    y=np.sin(pi*np.arange(L)/L)**2
    total=y[:,None]+y[None,:]
    return (2*np.sqrt(total[:,:,None]+y[None,None,:])).flatten()[1:]

def constants(L,fast=False):
    om=modes(L);N=L**3
    V=np.sum(1/om)/(2*N)
    F=math.exp(-k*k*V/2)
    lam2=k*k*np.sum(1/om**3)/(2*N)
    harmonic=np.sum(1/np.arange(1,L//2+1))
    assert lam2<=13*k*k*harmonic/64 and V<=13/16
    g=L**(-1.5)
    T=pi/(2*g*F)
    offset=k*(np.arange(1,L+1)-L/2)
    D=k*(.5*k-offset)/N
    if fast:
        # Fast limiting speed 1, p*=3, rest mass sqrt(7), velocity 3/4.
        p=3+offset/N
        e=np.sqrt(7+p*p)
        ep=np.sqrt(7+(p-k/N)**2)
        D=.75*k+k*(-2*p+k/N)/(e+ep)
        assert np.max(abs(D)) <= .5/(L**2*math.sqrt(7))+1e-14
    t=(D/(2*g*F))**2
    p=np.sin(pi/2*np.sqrt(1+t))**2/(1+t)
    err=g*math.sqrt(lam2)*(2+2*T*(g+max(abs(D))))
    change=np.sum(abs(np.diff(np.r_[0,p,0])))/(2*L)
    assert abs(change-max(p)/L)<1e-12
    return V,F,g,T,D,p,err,change

print('Projected dynamics only. L, F, projected probability, distance, norm error bound, guaranteed probability.')
for L in [2,4,8,16,32,64,100,128]:
    V,F,g,T,D,p,err,change=constants(L)
    print("%3d %.7f %.7f %.7f %.7f %.7f"%(L,F,p.mean(),change,err,max(0,p.mean()-err)))

print("Fast band limit 1. Vacuum projection estimate with phonon error included.")
print("L, projected charge, certified lower bound, upper bound on body distance, max mean absolute switch-off expectation.")
for L in [2,4,8,16,32,64,100,128]:
    V,F,g,T,D,p,err,change=constants(L,True)
    lower=max(0,p.mean()-err)
    upper=min(1.,change+err)
    print("%3d %.7f %.7f %.7f %.7g"%(L,p.mean(),lower,upper,2*g*math.sqrt(1-lower)))

def finite(side):
    # L=2. Cubic crystal, 7 relative normal coordinates.
    # One bright oscillator in each equal-frequency subspace, other modes stay dark.
    L=2;N=L**3;V,F,g,T,D,p,err,change=constants(L,True)
    om,cnt=np.unique(modes(L),return_counts=True)
    assert list(cnt)==[3,3,1]
    creation=np.diag(np.sqrt(np.arange(1,side)),k=-1)
    U=np.eye(1)
    for w,m in zip(om,cnt):
        alpha=k*np.sqrt(m/(2*N*w))
        U=np.kron(U,expm(-1j*alpha*(creation+creation.T)))
    energy=np.indices((side,)*3).reshape(3,-1).T@om
    n=len(energy)
    assert n==side**3
    blocks=[np.zeros((n,n),complex) for _ in range(L+1)]
    flip=phonon=work=0.
    for j,d in enumerate(D,1):
        H=np.block([[np.diag(energy),g*U.T.conj()],[g*U,np.diag(energy+d)]])
        ev,A=eigh(H)
        psi=A@(np.exp(-1j*ev*T)*A[0,:].conj())
        a,b=psi[:n],psi[n:]
        P=np.sum(abs(b)**2)
        blocks[j]+=np.outer(a,a.conj())/L
        blocks[j-1]+=np.outer(b,b.conj())/L
        cost=-2*g*(b.conj()@U@a).real
        vib=(abs(a)**2+abs(b)**2)@energy
        assert abs(cost-vib-d*P)<1e-10
        assert abs(cost)<=2*g*np.sqrt(P*(1-P))+1e-10
        flip+=P/L;phonon+=vib/L;work+=cost/L
    for j in range(1,L+1):blocks[j][0,0]-=1/L
    dist=sum(abs(eigvalsh(b)).sum() for b in blocks)/2
    assert dist+1.e-11>=flip/L
    return np.array([flip,dist,phonon,work])

print("Small oscillator truncation for fast band. L=2; levels, probability, return distance, vibration, switching work.")
runs=[finite(n) for n in (3,4,5,6)]
for n,v in enumerate(runs,3):print("%d %.8f %.8f %.8f %.8f"%((n,)+tuple(v)))
print("Last two truncations, max difference %.3g"%max(abs(runs[-1]-runs[-2])))
assert max(abs(runs[-1]-runs[-2]))<1e-5
