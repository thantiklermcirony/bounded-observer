"""Synthetic check of a bounded-site sensor. No timing data or physical trials."""
from math import pi, sin, sqrt, log, exp
import numpy as np
from scipy.linalg import eigh, eigvalsh
from scipy.stats import binom

X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
a=.3
c=1./20000

def clock(n):
    j=np.arange(1,n+1)
    h=np.sqrt(j*(n+1-j))/n
    return np.diag(h,1)+np.diag(h,-1),np.diag(1-2*np.arange(n+1)/n)

def sensor(n,d):
    L,M=clock(n)
    return np.kron(X+d*Z,np.eye(n+1))+c*(a*np.kron(np.eye(2),L)+np.kron(Z,M))

# Implement the three-site wall rule on the complete physical bit register.
for n in [1,3,5,7,9]:
    legal=np.array([2**k-1 for k in range(n+1)])
    Y=np.zeros((2**n,n+1))
    for r,bits in enumerate(legal):
        def bit(j):
            return 1 if j<0 else (bits>>j)&1
        for k in range(n):
            if bit(k-1)==1 and bit(k+1)==0:
                Y[bits^(1<<k),r]=sqrt((k+1)*(n-k))/n
        assert bit(n//2)==(r>n//2)
    L,M=clock(n)
    assert np.allclose(Y[legal],L)
    Y[legal]=0
    assert np.linalg.norm(Y)==0
    assert np.allclose(M.diagonal(),[1-2*int(x).bit_count()/n for x in legal])
print("5 domain-wall sizes, all legal columns and no leakage")

def alpha(d,r):
    v=d/np.hypot(1,d)
    return a*a/(a*a+v*v)*sin(r*pi/(2*a)*np.hypot(a,v))**2

# These are independent evolutions and the bound applies to their difference
# only after projecting onto the wrong answers, not as a vector distance.
print("n, worst actual sensor error, linear model error (grid only)")
for n in [9,17,33,65,129]:
    worst=approx=0.
    for b in (0,1):
        for d in np.linspace(-.125,.125,9)+b:
            w,V=eigh(sensor(n,d),driver="evd")
            r=np.linspace(7/8,9/8,17)
            t=r*pi*n/(2*a*c)
            y=(V@(V[0,:,None]*np.exp(-1j*w[:,None]*t))).reshape(2,n+1,-1)
            err=y[:,n//2+1:,:] if b else y[:,:n//2+1,:]
            probs=np.sum(abs(err)**2,axis=(0,1))
            worst=max(worst,max(probs))
            for x in r:
                p=alpha(d,x)
                pe=p if b else 1-p
                assert pe<.25
                approx=max(approx,binom.sf(n//2,n,pe))
    assert worst<256*exp(-.016*n)
    print('%3d  %.6e  %.6e'%(n,worst,approx))

# Physical invariant subspace including flag.
def deliver(n,k,d):
    tau=pi*n/(2*a*c)
    N=n+1
    H=np.kron(sensor(n,d),np.eye(4*N))
    shape=(2,N,N,2,2)
    for idx in range(len(H)):
        s,j,r,b,f=np.unravel_index(idx,shape)
        if r==n:continue
        nb=b^int(r+1==N//2 and j<N//2)
        nf=f^int(r+1==N//2+k and b)
        p=np.ravel_multi_index((s,j,r+1,nb,nf),shape)
        H[idx,p]=H[p,idx]=pi*sqrt((r+1)*(n-r))/(4*tau)
    w,V=eigh(H,driver="evd")
    assert max(abs(w))<=3+1e-10
    t=np.linspace(0,2*tau,17)
    wave=(V@(V[0,:,None]*np.exp(-1j*w[:,None]*t))).reshape(shape+(len(t),))
    for r in range(N):
        for b in (0,1):
            assert np.linalg.norm(wave[:,:,r,b,1-int(b and r>=N//2+k)])<1e-6
    assert np.max(abs(np.sum(abs(wave)**2,axis=(0,1,2,3,4))-1))<1e-9
    return np.sum(abs(wave[:,:,:,:,1,:])**2,axis=(0,1,2,3))

for d in [-.125,0,.125,.875,1,1.125]:
    p=deliver(9,1,d)
    assert max(abs(p[12:]-int(d>.5)))<.25
    print("d=% .3f D=3 n=9 actual flag at final 5 times"%d,*(f'{q:.5f}' for q in p[12:]))

def bound(n):
    return min(1,(2*sin(pi/8)**.75)**n+pi*(n+1)/2*
               (16*exp(-.008*n)+sqrt(2)*exp(-(n-1)*pi**2/1024)))
assert 3*log(2)/16-log(1.25)/2-.010>.008
assert 32*c*9*pi/(16*a)<.010
assert (1-.35**2/2)**2/(1+100/(9*65))>.75
assert .09/(.09+49/113)<.25
print('Conservative design calculations for D=4, no large matrices built')
for err in (.05,.001,1e-6):
    n=17
    while bound(n)>err:
        n+=2
    print('target %g n=%d JT=%.2f incident slope sum / J=%.9f'%(err,n,3*pi*n/(a*c),c/3))
