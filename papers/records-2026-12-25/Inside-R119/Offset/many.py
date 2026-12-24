"""Compare the phase integral, coherent majority and direct sector amplitudes."""
from fractions import Fraction as F
from math import comb,pi,sqrt
import numpy as np
rng=np.random.default_rng(1026)

def poly(N):
    m=(N+1)//2
    assert N in [2*m-1,2*m]
    result=[F(0)]*(N+1)
    for j in range(m,N+1):
        w=F(1,2) if 2*j==N else F(1)
        for k in range(N-j+1):
            result[j+k]+=comb(N,j)*comb(N-j,k)*(-1)**k*w
    alt=[F(0)]*(N+1)
    for j in range(m):
        for k in range(j+1):
            alt[m+k]+=comb(m-1+j,j)*comb(j,k)*(-1)**k
    assert result==alt and result[m]==comb(2*m-1,m)
    Q=np.polynomial.Polynomial
    s=Q([0.,1.])
    y1=Q([float(z) for z in result])
    assert max(abs((y1+y1(1-s)-1).coef))==0
    return result

def kernel(N,x):
    # Discrete Parseval with more nodes than the highest harmonic.
    z=2*pi*np.arange(len(x)+N+1)/(len(x)+N+1)
    w=abs(np.exp(1j*z[:,None]*np.arange(len(x)))@x)**2/len(z)
    assert abs(sum(w)-1)<1.e-12
    y=np.sin(z/2)**2
    m=(N+1)//2
    return w@(sum(comb(2*m-1,j)*y**j*(1-y)**(2*m-1-j) for j in range(m,2*m)))
def direct(N,x):
    H=np.ones((1,1))
    for _ in range(N):H=np.kron(H,np.array([[1.,1.],[1.,-1.]])/sqrt(2))
    k=np.array([i.bit_count() for i in range(2**N)])
    label=np.where(2*k==N,np.arange(2**N)>>(N-1),2*k>N)
    P=H[:,label==0]@H[:,label==0].T
    assert np.linalg.norm(P@P-P)<1.e-11
    # Reversibly compare all bits, copy the majority, uncompute.
    psi=rng.normal(size=len(k))+1j*rng.normal(size=len(k))
    psi/=np.linalg.norm(psi)
    work=np.zeros((len(k),len(k),2),complex)
    work[:,0,0]=psi
    def flip(i):
        f=1<<i
        X=np.arange(len(k))^f
        a=work.copy()
        shifted=a[:,X]
        work[:]=.5*(a+a[X]+shifted-shifted[X])
    for i in range(N):flip(i)
    work[:,label==1,:]=work[:,label==1,::-1]
    for i in reversed(range(N)):flip(i)
    assert np.linalg.norm(work[:,1:])<1e-12
    assert np.linalg.norm(work[:,0,0]-P@psi)<1e-12
    p=0
    u=np.pad(x,(N,N))
    for b in (0,1):
        projector=P if not b else np.eye(len(k))-P
        v=H[:,0 if b==0 else -1]
        w=0
        for n in range(len(x)+N):
            col=v*u[N+n-k]
            w+=np.linalg.norm(projector@col)**2
        p+=w/2
    return 1-p
for N in range(1,17):poly(N)
print('16 exact polynomial and half-band identities passed.')
for N in range(1,7):
    for M in [1,3,7,10]:
        for _ in range(3):
            x=rng.normal(size=M+1)+1j*rng.normal(size=M+1)
            x/=np.linalg.norm(x)
            assert abs(direct(N,x)-kernel(N,x))<1e-12
print('72 complex clock profiles, uncomputed ancillas, sectors and phase averages passed.')
print('Errors for the same exchange and majority rule. Values within a pair are identical.')
print(' M      N=1,2           N=3,4           N=5,6')
for M in [8,16,32,64,128,256]:
    x=(np.sin(pi*np.arange(1,M+2)/(M+2)))**4
    x/=np.linalg.norm(x)
    v=[kernel(n,x) for n in range(1,7)]
    assert max(abs(v[i]-v[i+1]) for i in [0,2,4])<1.e-12
    print('%3d    %.7e   %.7e   %.7e'%(M,v[0],v[2],v[4]))
