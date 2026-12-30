"""Full autonomous spectra, reduced-flag cross-checks and asymptotic design bounds."""
from math import exp, pi, sin, sqrt
import numpy as np
from scipy.linalg import eigh
from scipy.stats import binom

def basis_matrix(n,k,d,slow,full):
    # J=1. Coordinates are signal, clock, position, carried label [, flag].
    # k>0. With an omitted flag, it equals label above the destination.
    N=n+1
    c=N//2
    a=.001/n if slow else .001
    T=13.8*n/a
    g=np.sqrt(np.arange(1,N)*np.arange(n,0,-1))/n
    L=np.diag(g,1)+np.diag(g,-1)
    Z=np.diag([1.,-1.])
    X=np.array([[0.,1.],[1.,0.]])
    Hs=(np.kron(X+d*Z,np.eye(N))+a*np.kron(Z,L))/3
    shape=(2,N,N,2,2 if full else 1)
    dim=int(np.prod(shape))
    H=np.kron(Hs,np.eye(N*shape[3]*shape[4]))
    wrong=np.zeros(dim,dtype=bool)
    for idx in range(dim):
        s,j,r,l,f=np.unravel_index(idx,shape)
        if full:
            wrong[idx]=bool(f)
        else:
            wrong[idx]=bool(l and r>=c+k)
        if r==n:continue
        nl=l^int(r+1==c and j>=c)
        nf=f^int(full and r+1==c+k and l)
        dest=np.ravel_multi_index((s,j,r+1,nl,nf),shape)
        H[dest,idx]=H[idx,dest]=pi*sqrt((r+1)*(n-r))/(2*T)
    return H,wrong,T,shape

def solve(n,k,d,slow,full=False):
    H,yes,T,shape=basis_matrix(n,k,d,slow,full)
    w,V=eigh(H,driver='evd')
    assert max(abs(w))<1
    t=np.array([0,.25,.5,.625,.75,.825,.95,1])*T
    states=V@(V[0,:,None]*np.exp(-1j*w[:,None]*t))
    assert np.max(abs(np.sum(abs(states)**2,axis=0)-1))<2e-12
    if full:
        W=states.reshape(shape+(len(t),))
        for r in range(n+1):
            for b in (0,1):
                assert np.linalg.norm(W[:,:,r,b,1-int(b and r>=(n+1)//2+k)])<2e-8
    return np.sum(abs(states[yes])**2,axis=0)

count=0
for n,k in [(3,1),(5,1)]:
    for d in (-.125,0.,.125,.875,1.,1.125):
        for slow in [False,True]:
            y=solve(n,k,d,slow,True)
            z=solve(n,k,d,slow)
            assert abs(z-y).max()<1e-8
            count+=len(y)
print(count,'full versus compressed read probabilities matched at 1e-8')
# k <= n/8 in this run. No small-clock asymptotic claim.
for slow in [False,True]:
    err=[]
    for d in [-.125,0.,.125,.875,1.,1.125]:
        p=solve(9,1,d,slow)
        err.append(np.max(abs(p[4:]-float(d>.5))))
    print('n=9, D=3, slow=%d, sampled worst error %.6f'%(slow,max(err)))

def limit(n):
    a=2*sin(pi/8)**.75
    return min(1.,a**n+pi*(n+1)/2*(16*exp(-.0325*n)+sqrt(2)*exp(-(n-1)*pi*pi/1024)))

print('Sufficient designs from the bound. No large matrix computation.')
for D,bits in [(3,10),(100,20),(1000,20),(300,60)]:
    n=max(1,8*(D-2)+1)
    while limit(n)>2.**(-bits):
        n+=2
    assert binom.cdf((n+1)//2+D-3,n,sin(3*pi/8)**2)<=limit(n)+1e-12
    print('D=%d bits=%d n=%d JT=%d slow JT=%d'%(D,bits,n,13800*n,13800*n*n))
