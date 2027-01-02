"""Endpoint register transfer through an XX Jacobi chain."""
from math import pi,sqrt
import numpy as np
def near(x,y):assert np.max(abs(x-y))<3e-11

def path(n):
    x=1+2*pi*np.arange(n)/n
    diag=x.mean()
    off=np.array([pi*j/n*sqrt((n*n-j*j)/(4*j*j-1)) for j in range(1,n)])
    A=diag*np.eye(n)+np.diag(off,1)+np.diag(off,-1)
    E,Q=np.linalg.eigh(A)
    near(E,x);near(Q[0]**2,1/n)
    V=np.array([Q@(np.exp(-1j*E*j)*Q[0]) for j in range(n)])
    near(V.conj()@V.T,np.eye(n))
    return A
def system(A):
    n=len(A);d=1<<n
    H=np.zeros((d,d))
    for x in range(d):
        H[x,x]=x.bit_count()*A[0,0]
        for j in range(n-1):
            if (x>>j)&3 in [1,2]:H[x^(3<<j),x]=A[j,j+1]
    E,Q=np.linalg.eigh(H)
    U=(Q*np.exp(-1j*E))@Q.T
    return H,U

def sweep(psi,U,n):
    # Axis 0 = system string, axis 1 = external memory. Trailing references.
    d=1<<n
    for j in range(n):
        a=psi.reshape((d//2,2,d>>(j+1),2,1<<j,-1))
        psi=a.swapaxes(1,3).copy().reshape(d,d,-1)
        psi=(U@psi.reshape(d,-1)).reshape(d,d,-1)
    return psi

def check(n):
    d=1<<n
    A=path(n)
    H,U=system(A)
    basis=np.eye(d)
    start=np.zeros((d,d,d),complex);start[:,0,:]=basis
    after=sweep(start,U,n)
    near(after[1:,:,:],0)
    unload=after[0,:,:]
    near(unload.conj().T@unload,basis)
    start[:,:,:]=0
    start[0,:,:]=basis
    end=sweep(start,U,n)
    near(end[:,1:,:],0)
    load=end[:,0,:]
    near(load.conj().T@load,basis)
    Q,_=np.linalg.qr(np.random.default_rng(n).normal(size=(d,d)))
    change=load.conj().T@Q@unload.conj().T
    after[0,:,:]=change@after[0,:,:]
    result=sweep(after,U,n)
    near(result[:,1:,:],0)
    near(result[:,0,:],Q)
    return np.max(abs(result[:,0,:]-Q))

if __name__=='__main__':
    for n in range(2,51):path(n)
    print('Jacobi spectra, boundary weights and orthogonality 49 chains')
    for n in range(2,7):
        err=check(n)
        print(n,"sites",1<<n,"coherent basis columns, memory restored",err<1e-11)
    H,U=system(path(6))
    E,Q=np.linalg.eigh(H)
    p=np.exp(-.25*E);p/=p.sum()
    mean=p@E
    b=(mean-E[0])/(E[-1]-E[0])
    assert 0<b<.5
    print("Six sites at beta=.25, illustrative energy-only match")
    print("thermal energy, two-level weight, full control work",f"{mean:.8f} {b:.8f} {(mean-(1-b)*E[0]-b*E[1]):.8f}")
