"""Derivative estimate for the two-reading event. Independent synthetic tests."""
import numpy as np
from math import factorial as fact
from scipy.linalg import expm
rng=np.random.default_rng(341)
def event(H,sel,h,N,noise,width=0):
    D=len(H)
    omega=max(width,np.ptp(np.linalg.eigvalsh(H)))
    direct=np.sum(abs(H[sel])**2)/D
    w=np.array([2*(-1)**(j+1)*fact(N)**2/(j*j*fact(N-j)*fact(N+j)) for j in range(1,N+1)])
    p=np.array([np.sum(abs(expm(-1j*H*j*h)[sel])**2)/D for j in range(1,N+1)])
    raw=w@p/h**2
    est=w@np.clip(p+noise*np.sign(w),0,1)/h**2
    remainder=fact(N)**2*h**(2*N)*omega**(2*N+2)/(2*fact(2*N+2))
    bound=remainder+noise*sum(abs(w))/h**2
    assert abs(raw-direct)<=remainder+2e-12
    assert abs(est-direct)<=bound+2e-12
    H0=H.copy()
    H0[sel]=0
    diff=expm(-1j*.28*H)-expm(-1j*.28*H0)
    assert np.linalg.norm(diff,2)<=.28*np.sqrt(D*direct)+1.e-12
    return direct,raw,est,bound

def flip(j):return np.eye(8)[np.arange(8)^j]
a=sum(flip(j) for j in (1,2,4))
b=-flip(7)
assert np.allclose(expm(-1j*np.pi/2*a),expm(-1j*np.pi/2*b))
sel=flip(7).astype(bool)
print("Three bits. Same tick at pi/2, common width cap 6. Absolute probability uncertainty 0.0001 per wait.")
print("device      waits   true weight  ideal estimate   perturbed   error bound")
for label,H in [('separate',a),('together',b)]:
    for N in (1,3,6):
        vals=event(H,sel,.14,N,1.e-4,6)
        print(f"{label:10} {N:5}    "+"  ".join(f"{v:11.7f}" for v in vals))
        if N==6:assert vals[3]<.02
P=(np.eye(8)+flip(7))/2
for j in range(1,24):assert np.linalg.norm(expm(-2j*np.pi*j*P)-np.eye(8))<1.e-10
assert np.sum(abs(P[sel])**2)/8==.25
for trial in range(240):
    n=rng.integers(3,12)
    H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    H=(H+H.conj().T)/np.sqrt(n)
    nlab=rng.integers(2,n+1)
    labels=rng.integers(0,nlab,size=n)
    m=np.triu(rng.uniform(size=(nlab,nlab))<.5,1)
    mask=(m|m.T)[labels[:,None],labels]
    event(H,mask,.14,1+trial%6,1.e-5)
print("240 random Hermitian and coarse-label cases. Noiseless and perturbed bounds passed.")
print("Whole-turn alias matches every integer tick by construction. Tested ticks 1 to 23.")
