"""Four momentum settings. Recovery from opposing ray coefficients and stress tests."""
import numpy as np
from math import sqrt,atanh,pi,log
from itertools import combinations
rng=np.random.default_rng(198)
rays=np.vstack([np.eye(3),np.ones(3)/sqrt(3)])
def law(A,m,d):
    def v(p):return d+A@p/sqrt(m*m+p@A@p)
    return v

def bins(v):
    # Unknown even calibration, different at every direction and preparation
    strength=rng.uniform(.05,6,4)
    k=rays@v
    assert np.linalg.norm(v)<1
    length=np.linalg.norm(np.cross(rays,v),axis=1)
    common=strength*length**2
    return np.column_stack([common/(1-k)**2,common/(1+k)**2])

def read(c):
    ok=np.flatnonzero(c.sum(axis=1)>1.e-25)
    if not len(ok): return np.zeros(3)
    assert len(ok)>=3
    u,w=np.sqrt(c[ok]).T
    return np.linalg.lstsq(rays[ok],(u-w)/(u+w),rcond=None)[0]

def recover(probe,P):
    p=P*np.eye(3)[0]
    plus,minus=probe(p),probe(-p)
    d=(plus+minus)/2
    b=(plus-minus)/2
    a=p@b
    assert a>0
    momenta=[p]
    effects=[b]
    ratios=[1.]
    W=[]
    for j in (1,2):
        t=P*np.eye(3)[j]
        w=t-p*((t@b)/a)
        w=P*w/np.linalg.norm(w)
        k=2*p+w
        y=probe(k)-d
        B=k@y
        C=p@y
        r=2*a/C
        assert r>1
        W.append((r*B-a)/(r*r-1))
        momenta.append(k)
        effects.append(y)
        ratios.append(r)
    u=sum(W)/len(W)
    H=np.column_stack(effects)@np.diag(ratios)*u
    return d,sqrt(u*u-u*a),H@np.linalg.inv(np.column_stack(momenta)),min(ratios[1:])-1

for ray in rays:
    for speed in (-.86,-.1,.3,.75):
        assert np.linalg.norm(read(bins(ray*speed))-ray*speed)<1e-12
assert np.array_equal(read(bins(np.zeros(3))),np.zeros(3))
for sel in combinations(range(4),3):
    assert abs(np.linalg.det(rays[list(sel)]))>.55
print("All four blind-ray directions and a zero vector recovered.")

errors=[]
for _ in range(600):
    O,_=np.linalg.qr(rng.normal(size=(3,3)))
    A=O@np.diag(rng.uniform(.09,.72,3))@O.T
    m=rng.uniform(.4,2)
    d=rng.normal(size=3)
    d*=.09/np.linalg.norm(d)
    v=law(A,m,d)
    calls=[]
    def probe(p):
        calls.append(p)
        return read(bins(v(p)))
    D,M,Q,sep=recover(probe,.28)
    assert len(calls)==4 and sep>0
    errors.append(max(np.linalg.norm(D-d),abs(M-m),np.linalg.norm(Q-A)))
assert max(errors)<1e-10
print("600 anisotropic cases. Four preparations each. All drift, mass and matrix errors below 1e-10.")

# At one radius a continuum of isotropic choices agree.
R=.25
g=.12
for q in (.2,.4,.6):
    m=R*sqrt(q*q/(g*g)-q)
    assert abs(q*R/np.hypot(m,sqrt(q)*R)-g)<1e-14
print("Three different masses and isotropic forms agree on a whole sphere of momentum.")

A=np.array([[.55,.08,-.03],[.08,.43,.02],[-.03,.02,.34]])
m=1.
d=np.array([.04,-.01,.05])
v=law(A,m,d)
for P in (.3,.1,.03,.01):
    vals=[]
    for j in range(72):
        def noisy(k):
            coeff=bins(v(k))
            return read(coeff*(1+1e-7*rng.uniform(-1,1,coeff.shape)))
        D,M,Q,sep=recover(noisy,P)
        vals.append(abs(M-m))
    print("P=%.2f. Median absolute mass error with 1e-7 relative coefficient noise %.3e."%(P,np.median(vals)))

# Integrated strength in rapidity variables.
t,wt=np.polynomial.legendre.leggauss(256)
for b in (.01,.1,.45,.76,.9,.99):
    val=2*pi*np.dot(wt,b*b*(1-t*t)/(1-b*t)**2)
    assert abs(val-8*pi*(atanh(b)/b-1))<1e-10
print("Six integrated angular coefficients match the hyperbolic expression.")
