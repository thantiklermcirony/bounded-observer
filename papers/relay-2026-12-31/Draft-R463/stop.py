"""Capped waiting law and two-inspection stability. Synthetic checks."""
from math import sqrt,ceil
import numpy as np

def clock(n,r):
    V=np.zeros((n,n))
    a,b=sqrt(r),sqrt(1-r)
    V[:2,0]=[a,b]
    V[:2,-1]=[b,-a]
    V[2:,1:-1]=np.eye(n-2)
    return V

def firstMass(V,k,L):
    x=V[k:,0]
    y=x.copy()
    B=V[k:,k:]
    seq=[]
    for _ in range(L-1):
        seq.append(np.vdot(y,y).real)
        y=B@y
    return np.array(seq)

count=0
for n in range(2,22):
    for r in (.1,.5,.85):
        V=clock(n,r)
        assert np.allclose(V.T@V,np.eye(n))
        # Columns hold the clock amplitudes conditional on shift count.
        M=np.zeros((n,n+3))
        M[0,0]=1.
        for j in range(1,n+2):
            M[0]=np.roll(M[0],1)
            M=V@M
            if j<=n:
                p=np.zeros(n+3)
                p[1:j]=(1-r)*r**np.arange(j-1)
                p[j]=r**(j-1)
                assert np.allclose(M.T@M,np.diag(p))
                count+=1
            else:
                assert M[:,1]@M[:,1] < 1-r-1e-9
        z=np.exp(2j*np.pi*np.arange(n)/n)
        f=np.eye(n,dtype=complex)[:,[0]]@np.ones((1,n))
        for _ in range(n):
            f[0]*=z
            f=V@f
        F=z[None,:]**np.arange(1,n+1)[:,None]
        assert np.allclose(f.conj().T@f,F.conj().T@np.diag(p[1:n+1])@F)
print('exact prefix channels',count,'phase Gram tests',60)

rng=np.random.default_rng(8864)
count=0
for n in range(2,17):
    for k in range(1,n):
        for _ in range(4):
            V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
            Q=np.diag([0]*k+[1]*(n-k))
            P=np.eye(n)-Q
            s=np.linalg.norm(Q@V[:,0])
            a=np.linalg.norm(P@V[:,0])
            f=P@V[:,0]/a
            b=Q@V[:,0]/s
            R=np.eye(n)+(s-1)*(np.outer(f,f.conj())+np.outer(b,b.conj()))
            R+=a*(np.outer(b,f.conj())-np.outer(f,b.conj()))
            Y=R@V
            assert np.allclose(Y[:,0],b)
            L=2*n+2
            p=firstMass(V,k,L)
            q=firstMass(Y,k,L)
            assert max(p.sum(),q.sum())<=n-k+1e-9
            assert np.all(1-q<=(p[0]-p)/(1-a)**2+1e-9)
            count+=1
print('complex units and all active ranks',count)
r,eps,L=.5,.001,1000
lower=1+ceil((L-1)*(1-2*eps/(1-sqrt(r+eps))**2))
print('r=.5 error=.001 horizon=1000, clock dimension at least',lower)
assert lower==977
