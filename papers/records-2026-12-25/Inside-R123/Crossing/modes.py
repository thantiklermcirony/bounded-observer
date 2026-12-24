"""Independent unitary characteristic mesh and inverse tests. Synthetic."""
import numpy as np
from numpy.linalg import norm,svd,solve
from scipy.special import j0
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
def grid(n):return (np.arange(n)+.5)/n
def profiles(t,x):
    v=np.arccosh(1/(1-t))/2
    r=np.tanh(v)**2
    f=np.sqrt(v*(1+r)/np.sqrt(r)/(1-r))/np.cosh(v*(2-x))
    h=np.sqrt(v/np.sqrt(r))/np.cosh(v*(2*x-1))
    return f,h
def ideal(n,t):
    x=grid(n)
    v=np.arccosh(1/(1-t))/2
    return v*np.sqrt(2)/np.cosh(v*(2-x[None,:]-2*x[:,None]))
def mesh(G):
    # Each row is the next ray. Compose n^2 conservative crossing rotations.
    # One prefix scan eliminates the spatial loop.
    n=len(G)
    R=np.eye(n,dtype=complex)
    K=[]
    for row in G:
        u=row/n
        c=np.cos(abs(u))
        assert c.min()>.7
        s=u*np.sinc(abs(u)/np.pi)
        q=np.cumprod(c)
        out=q[:,None]*np.cumsum((s/q)[:,None]*R,axis=0)
        R=c[:,None]*R
        R[1:]-=np.conj(s[1:,None])*out[:-1]
        K.append(out[-1])
    K=np.array(K)
    assert norm(K.conj().T@K+R.conj().T@R-np.eye(n))<1e-10
    log=-np.linalg.slogdet(R.conj().T@R)[1]
    assert abs(log+2*np.log(np.cos(abs(G)/n)).sum())<1e-10
    return K,log
for n in (24,48,96,192):
    t=.99
    f,h=profiles(t,grid(n))
    ga=ideal(n,t)
    for sgn in (1,-1):
        K,G=mesh(ga if sgn==1 else -ga[::-1,::-1])
        if sgn==1:
            M=K
        else:
            # B to A from a blank A strip is A to B upon swapping the axes and changing sign.
            B,_=mesh(ga[::-1,::-1].T)
    idealK=np.sqrt(t)*np.outer(h,f)/n
    diff=norm(M-idealK)
    singular=svd(M,compute_uv=False)
    p=norm(B@M@(f/norm(f)))**2
    assert diff<7/n**2 and abs(G+np.log(1-t))<18/n**2
    assert abs(p-t*t)<9/n**2
    print('n %3d  log cost %.7f  map gap %.7f  second mode %.8f  pair %.8f'%(n,G,diff,singular[1],p))
# Constant-cap comparison via the exact real Bessel kernels and a quadrature grid.
x,w=leggauss(64)
x=(x+1)/2
w=w/2
for cap in [.4,1.,1.6,2.2]:
    kernel=cap*j0(2*cap*np.sqrt(x[:,None]*(1-x)[None,:]))
    k=kernel*np.sqrt(w[:,None]*w[None,:])
    ts=svd(k,compute_uv=False)**2
    assert abs((-np.log1p(-ts)).sum()-cap**2)<1e-10
    rank1=np.tanh(cap)**2
    assert ts[0]>rank1
    print('cap %.1f   constant top %.9f   one-mode peak %.9f   area ceiling %.9f'%(cap,ts[0],rank1,1-np.exp(-cap**2)))
# Inverse discretized in x by a half-diagonal cell approximation. Prescribed
# row rates on a w grid. Every step uses a matrix exponential to preserve order.
rng=np.random.default_rng(123)
def inverse(n,m):
    L=rngT[:n].copy()
    v=np.arange(m)/m+.5/m
    U=np.stack([np.exp(1j*2*np.pi*k*v) for k in (0,1,3)],axis=1)
    rows=(U*np.sqrt([.74,.38,.16]))@L.conj().T
    R=np.eye(n,dtype=complex)
    recovered=[]
    cost=0.
    def gen(k,r):
        c=solve(r.T,k)
        C=np.outer(c.conj(),c)
        return c,np.tril(C,-1)+np.diag(.5*np.diag(C))
    for k in rows:
        _,A=gen(k,R)
        half=expm(-.5*A/m)@R
        c,B=gen(k,half)
        recovered.append(c@expm(-.5*B/m)@R)
        cost+=norm(c)**2/m
        R=expm(-B/m)@R
    target=-np.log((1-.74)*(1-.38)*(1-.16))
    err=norm(rows-np.array(recovered))/np.sqrt(m)
    assert err<9/m**2 and abs(cost-target)<70/m**2
    print('inverse %4d   map gap %.8f   cost gap %.8f'%(m,err,abs(cost-target)))
rngT=np.linalg.qr(rng.normal(size=(12,3))+1j*rng.normal(size=(12,3)))[0]
for m in (80,160,320,640):inverse(12,m)
