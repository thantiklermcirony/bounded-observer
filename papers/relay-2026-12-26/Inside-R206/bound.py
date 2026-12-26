"""R206. One-species record budgets. Synthetic calculations, not apparatus data."""
from math import asin, asinh, atan, sinh, sin, sqrt, pi, factorial
from fractions import Fraction as Q
from itertools import combinations, product
import numpy as np

def A(t,a):
    return 2*atan(sinh(t)/a)

def S(t,a):
    z=sinh(t)
    return (z-1j*a)/(z+1j*a)

def g(v,x,y,a):
    return A(abs(v-x),a)-A(abs(v-y),a)

def osc(l,r,x,y,a):
    pts=[l,r]+[z for z in (x,y) if l<z<r]
    values=[g(v,x,y,a) for v in pts]
    return max(values)-min(values)

def radius(z):
    return sin(min(z,pi)/2)

def parity_limit(n):
    return sqrt(1-max(0,1-n)**2)

def D(x,y):
    return .5*np.abs(np.linalg.eigvalsh(x-y)).sum()

def normed(matrix):
    y=matrix@matrix.conj().T
    return y/np.trace(y).real

def near(x,y):
    assert np.max(np.abs(x-y))<1e-10

rng=np.random.default_rng(206)
# Fixed-count example. Compare sine at the threshold angles by rational bounds.
def atan_bounds(x):
    partial=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(10))
    return partial,partial+x**21/21
p0,p1=atan_bounds(Q(1,5))
q0,q1=atan_bounds(Q(1,239))
lo,hi=16*p0-4*q1,16*p1-4*q0
def sine_bounds(x):
    partial=sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(10))
    return partial,partial+x**21/factorial(21)
r=Q(9,13)+Q(1,14)
assert hi/(3*r)<lo/2
assert sine_bounds(13*hi/30)[1] < Q(49,50) < sine_bounds(lo/(3*r))[0]
threshold=2*asin(.98)
print('Ten readers, 1 percent marginal error, available phase 2pi/3')
print('Number-diagonal mean lower bound %.9f'%(100*threshold/(2*pi/3)))
print('131 fixed particles: required %.9f, available %.9f'%(threshold*float(r),2*pi/3))
print('Parity-coherent mean infimum %.9f'%(10*(1-2*sqrt(.01*.99))))

# Test arbitrary locations and the three monotonic pieces.
for _ in range(1024):
    a=rng.uniform(.01,1)
    x,y=sorted(rng.uniform(-3,3,2))
    z=sorted(rng.uniform(-8,8,20))
    samples=sorted(z+[x,y])
    v=[g(t,x,y,a) for t in samples]
    assert sum(abs(t-u) for t,u in zip(v,v[1:]))<=4*A(y-x,a)+1e-11
    one=sorted(x-rng.uniform(.001,8,24))
    assert sum(osc(l,r,x,y,a) for l,r in zip(one[::2],one[1::2]))<=A(y-x,a)+1e-11
    near(S(y-x,a),np.exp(1j*(A(y-x,a)-pi)))
print('1024 tests of phase variation and normalization.')

# Each of two readers has a vacuum and two configurations at counts 1, 2 and 3.
def configurations(c):
    return [()]+[tuple(c+h+.004*l for l in range(n))
                 for n in (1,2,3) for h in (-.05,.05)]

def interaction(conf,a):
    return np.prod([S(abs(v-u),a) for v,u in combinations(conf,2)],dtype=complex)

def readout_phase(conf,x,a):
    return np.prod([S(abs(v-x),a) for v in conf],dtype=complex)

def reductions(rho):
    cube=rho.reshape(7,7,7,7)
    return [np.trace(cube,axis1=i,axis2=i+2) for i in (1,0)]

def diagonal(t,r):
    return t[:,None]*r*t.conj()[None,:]

def model(kind):
    a=rng.uniform(.03,1)
    x=rng.uniform(.3,1)
    y=x+rng.uniform(.1,2)
    supports=np.array([[x,x+.05],[y,y+.05]])
    p=rng.uniform(.05,.95,size=2)
    mu=np.stack((p,1-p),axis=1)
    # Use an arbitrary correlated transport of the source laws.
    t=rng.uniform(max(0,p.sum()-1),min(p))
    coupling=np.array([[t,p[0]-t],[p[1]-t,1-p.sum()+t]])
    near(coupling.sum(axis=0),mu[1])
    near(coupling.sum(axis=1),mu[0])
    costs=np.array([[A(abs(v-u),a) for v in supports[1]] for u in supports[0]])
    budget=np.sum(coupling*costs)
    centers=(-.4,0)
    m=[configurations(c) for c in centers]
    conf=[c+d for c,d in product(*m)]
    n=np.array(list(map(len,m[0])))
    counts=np.array(list(map(len,conf)))
    phases=np.array([interaction(t,a) for t in conf])
    R=rng.normal(size=(49,4))+1j*rng.normal(size=(49,4))
    if kind=='fixed': R[counts!=3]=0
    if kind=='parity': R[counts%2!=0]=0
    if kind=='vacpair': R[(counts%2!=0)|(counts>2)]=0
    R[0]*=20
    rho=normed(R)
    common=diagonal(phases,rho)
    tau=reductions(common)
    # Direct full outgoing reader density vs the local multiplier argument.
    direct=[]
    for z,w in zip(supports,mu):
        rr=sum(prob*diagonal(phases*np.array([readout_phase(t,v,a) for t in conf]),rho)
               for v,prob in zip(z,w))
        direct.append(reductions(rr))
    available=coherence=metric=total=required=0
    for j in [0,1]:
        c=centers[j]
        spread=np.array([[osc(c-.06,c+.06,u,v,a) for v in supports[1]] for u in supports[0]])
        b=np.sum(coupling*spread)
        available+=b
        state=tau[j]
        mean=np.dot(state.diagonal().real,n)
        total+=mean
        dephased=state*(n[:,None]==n[None,:])
        coh=D(state,dephased)
        coherence+=coh
        branches=[]
        for i,(z,w) in enumerate(zip(supports,mu)):
            local=sum(prob*diagonal(np.array([readout_phase(t,v,a) for t in m[j]]),state)
                      for v,prob in zip(z,w))
            near(local,direct[i][j])
            branches.append(local)
        dist=D(*branches)
        metric+=dist
        assert dist<=radius(mean*b)+2*coh+1.e-10
        assert mean*budget+sqrt((pi/2)**2+1)*sqrt(max(0,1-dist**2))>=pi/2-1e-10
        assert dist<=parity_limit(2*mean)+1.e-10
        if kind!='arbitrary':
            near(state,state*((n[:,None]-n[None,:])%2==0))
            assert dist<=parity_limit(mean)+1e-10
        if kind=='fixed':
            near(coh,0)
            required+=2*asin(min(dist,1))/mean
        prior=rng.uniform(.01,.99)
        weighted=prior*branches[0]-(1-prior)*branches[1]
        err=(1-np.abs(np.linalg.eigvalsh(weighted)).sum())/2
        assert err+1e-10>=min(prior,1-prior)*(1-dist)
    assert available<=budget+1e-10 and required<=budget+1e-10
    assert metric<=2*coherence+sqrt(total*budget/2)+1e-10

for kind in ('fixed','parity','vacpair','arbitrary'):
    for trial in range(64):model(kind)
print('256 mixed joint readers. Conditional trace, priors, number, parity and coherence checks passed.')

# Margolus-Levitin bound, including highly coherent readers at arbitrary counts.
for _ in range(512):
    a=rng.uniform(.01,1)
    x=0.
    y=rng.uniform(.001,3)
    weights=rng.dirichlet(np.ones(9))
    n=np.arange(9)
    v=-rng.uniform(.01,2,9)
    t=np.array([-i*g(r,x,y,a) for i,r in zip(n,v)])
    assert np.min(t)>=0
    z=weights@np.exp(1j*t)
    assert t@weights<=A(y,a)*(n@weights)+1e-12
    assert t@weights+sqrt((pi/2)**2+1)*abs(z)>=pi/2-1e-12
    near(A(asinh(a),a),pi/2)
print('512 phase-budget checks and the unit-count threshold d=asinh(a).')

# Sharp one-sided phase allocations and variable pair occupancy.
def point(target,x,y,a):
    lo,hi=x-35,x
    assert -g(lo,x,y,a)<target<-g(hi,x,y,a)
    for _ in range(80):
        mid=(lo+hi)/2
        if -g(mid,x,y,a)<target:lo=mid
        else:hi=mid
    return (lo+hi)/2

for a in [.01,.2,.5,1.]:
    x,y=0.,asinh(sqrt(3)*a)
    cap=A(y-x,a)
    near(cap,2*pi/3)
    slack=cap-threshold*float(r)
    left=slack/32
    previous=x-36
    for n in [13]*9+[14]:
        right=left+threshold/n+slack/20
        l,v=[point(t,x,y,a) for t in (left,right)]
        assert previous<l<v<x
        previous=v
        angle=n*osc(l,v,x,y,a)
        assert threshold<angle<pi
        assert (1-radius(angle))/2<.01
        left=right+slack/32
    c=point(pi/2,x,y,a)
    near((S(x-c,a)/S(y-c,a))**2,-1)
    # Ten idealized pairs centered at distinct neighboring rapidities.
    centers=c+np.arange(10)*a*1e-7
    assert centers[-1]<0
    q=.401
    worst=0
    for j,w in enumerate(centers):
        fringe=1+0j
        for i,u in enumerate(centers):
            if i!=j:fringe*=1-q+q*S(abs(w-u),a)**4
        distance=sqrt(q*(1-q))*abs(fringe)*abs(S(x-w,a)**2-S(y-w,a)**2)
        assert distance<=parity_limit(2*q)+1e-12
        worst=max(worst,(1-distance)/2)
    assert worst<.01
    print('a=%.2f ten fixed-count intervals pass. Pair occupancy %.3f, worst marginal error %.8f'%(a,q,worst))
print('Discrete phase tests only. Finite wave packets require approximation margins.')

