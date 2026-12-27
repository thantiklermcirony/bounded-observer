"""Exact excursion tests, mixed-state phase drift and word error controls."""
import math
from itertools import product
import numpy as np
rng=np.random.default_rng(320286)
pi=np.pi
def check(x,y):assert np.max(np.abs(x-y))<3e-10,(x,y)
def pure(d,a,b):
    x=np.zeros(d)
    m=d-a-b
    x[a:d-b]=np.sin(pi*np.arange(1,m+1)/(m+1))*np.sqrt(2/(m+1))
    return x
def make(d,a,b,t):
    m=d-a-b
    J=(np.diag(np.ones(m-1),1)+np.diag(np.ones(m-1),-1))/2
    u,v=np.linalg.eigh(J)
    p=np.exp(t*(u-u.max()))
    p=p/p.sum()
    rho=np.zeros((d,d))
    rho[a:d-b,a:d-b]=(v*p)@v.T
    r=u@p
    logZ=np.log(np.exp(t*u).mean())
    cost=np.log(d)+p@np.log(p)
    check(cost,np.log(d/m)+t*r-logZ)
    check(rho[np.arange(d),(np.arange(d)+1)%d].sum(),r)
    return rho,r
def loss(weights,j,t):
    k=np.arange(len(weights))
    return 1-(weights@np.cos(t*(j+k-(k+j)%len(weights))))
def word(d,a,b,x,steps):
    seq=x.copy()
    n=np.arange(d)
    weights=abs(x)**2
    j=0;phase=0.;t=0.;bound=0.
    for k,s in steps:
        seq=np.roll(seq,k)*np.exp(-1j*s*n)
        j+=k
        phase+=j*s
        bound+=sum(np.sqrt(2*max(loss(weights,j,q),0.)) for q in (t,t+s))
        t+=s
    target=np.roll(np.exp(-1j*n*t)*x,j)*np.exp(-1j*phase)
    return np.linalg.norm(seq-target),bound
loops=trips=0
for a,b,m in product(range(5),range(5),range(1,10)):
    if a+b==0:continue
    d=a+b+m
    x=pure(d,a,b)
    check(np.vdot(x,np.roll(x,1)),np.cos(pi/(m+1)))
    for z in (0.,.35,2.,9.):
        rho,r=make(d,a,b,z)
        for j in range(-a,b+1):
            check(loss(rho.diagonal(),j,pi/d),0.)
            loops+=1
    for j in (-a-1,b+1):
        check(loss(abs(x)**2,j,pi/d),4*np.sin(pi/(m+1))**2/(m+1))
        check(loss(abs(x)**2,j,2*pi/d),0.)
    for N in [17,113]:
        jumps=np.diff(np.r_[0,rng.integers(-a,b+1,N),0])
        steps=list(zip(jumps,rng.uniform(-1,1,N+1)))
        error,_=word(d,a,b,x,steps)
        assert error<1e-10
        noisy=x+(.01*rng.normal(size=d))
        noisy=noisy/np.linalg.norm(noisy)
        error,limit=word(d,a,b,noisy,steps)
        assert error<limit+1e-10
        trips+=1
print(loops,"prepared Gibbs loops,",trips,"long words and",trips,"disturbed-state bounds passed.")
print("432 just-outside tests and grid aliases passed.")

def pathcost(n,r):
    if n==1:return 0.
    lo=0.
    hi=200.
    nodes=np.cos(pi*np.arange(1,n+1)/(n+1))
    for _ in range(50):
        t=(lo+hi)/2
        p=np.exp(t*nodes)
        if p@nodes/p.sum()<r:lo=t
        else:hi=t
    return t*r-np.log(p.mean())
# Check algebraic support for grade sets with gaps and degeneracies.
count=0
for mask in range(1,2**9):
    F={i for i in range(9) if mask>>i&1}
    for a,b in product(range(4),repeat=2):
        if a+b==0:continue
        S={i for i in F if all(i+j in F for j in range(-a,b+1))}
        assert not S or len(S)+a+b<=len(F)
        count+=1
print(count,"exhaustive grade and range tests on a nine-site line.")
for a,b in [(1,0),(1,1),(2,2),(4,4),(5,7)]:
    m=math.ceil(pi/math.acos(.9))-1
    d=m+a+b
    cost=(np.log(d/m)+pathcost(m,.9))/np.log(2)
    print('Range [%2d,%2d] at 90%%. Minimum dimension %2d. Joint cost at that size %.7f bits.'%(-a,b,d,cost))
# Small missed population and recovery by the alias-free loop Fourier tests.
for _ in range(300):
    a,b=rng.integers(1,6,size=2)
    m=int(rng.integers(2,15))
    d=m+a+b
    rho,r=make(d,a,b,rng.uniform(.2,7))
    w=rng.uniform(1e-6,.005)
    v=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    shift=v@v.conj().T
    state=(1-w)*rho+w*shift/np.trace(shift)
    N=d+max(a,b)
    angles=2*pi*np.arange(N)/N
    eps=0.
    for j in range(-a,b+1):
        if not j:continue
        delta=max(0.,np.mean([loss(state.diagonal().real,j,t) for t in angles]))
        eps+=2*delta-delta*delta
    assert 1-state.diagonal()[a:d-b].sum().real<=eps+1e-10 and 0<eps<.5
    r0=np.real(np.trace(state@np.diag(np.ones(d-1),-1)))
    rstar=max(0.,r0-eps-2*np.sqrt(eps))
    assert rstar<=np.cos(pi/(m+1))+1e-10
    entropy=-eps*np.log(eps)-(1-eps)*np.log(1-eps)
    bound=np.log(d/m)-entropy+(1-eps)*pathcost(m,rstar)-eps*max(0.,np.log((a+b)/m))
    spectrum=np.linalg.eigvalsh(state)
    assert np.log(d)+spectrum@np.log(spectrum)>=bound-1e-10
print("300 imperfect joint scans passed with both narrow and wide excursions.")
