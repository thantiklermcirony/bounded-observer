"""R551. Synthetic states only. Python 3.11 with NumPy."""
from math import sqrt, comb
import numpy as np

rng = np.random.default_rng(551)

def lower(m,p,r):
    return r/m+max(0,abs(m*p-1)*sqrt(r)-m*sqrt(p*(1-p)*(1-r)))**2/(m*(m-1))

def read(v,measures):
    # Conditional, subnormalized environment vectors for one pure input.
    m = len(v)
    p = np.linalg.norm(v.sum(axis=0))**2/m
    scores = np.array([np.vdot(w,h@w).real for w,h in zip(v,measures)])
    mixed = sum(np.outer(w,w.conj()) for w in v)
    q = np.trace(sum(measures)@mixed).real/m
    shifts = [sum(np.vdot(w,h@w).real for w,h in
                  zip(np.roll(v,g,axis=0),measures)) for g in range(m)]
    assert abs(np.mean(shifts)-q)<2e-12
    return p, scores.sum(), q

def model(m,p,r):
    h,f = np.eye(m+2)[-2:]
    rays = (np.eye(m+2)[:m]-np.eye(m+2)[:m].mean(axis=0))*sqrt(m/(m-1))
    x,c = (m*p-1)*sqrt(r),m*sqrt(p*(1-p))
    t = np.clip(-x/c,-sqrt(1-r),sqrt(1-r)) if c else 0.
    v = sqrt(p)*h+sqrt(1-p)*rays
    w = sqrt(r)*v+t*(sqrt(1-p)*h-sqrt(p)*rays)+sqrt(max(0,1-r-t*t))*f
    assert np.allclose((w*w).sum(axis=1),1,rtol=0,atol=2e-12)
    return v/sqrt(m),[np.outer(a,a) for a in w]

def cmat(shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)

ends = tests = 0
for m in range(2,11):
    for p in [0,.001,1/m,.5,.75,.99,1]:
        for r in [0,.01,.1,.5,.9,.99,1]:
            v,es = model(m,p,r)
            for inv in [False,True]:
                a,b,c = read(v, [np.eye(m+2)-e for e in es] if inv else es)
                y = lower(m,p,r)
                expect = (p,1-r,1-y) if inv else (p,r,y)
                assert np.max(np.abs(np.array([a,b,c])-expect))<2e-12
                ends += 1
    for j in range(150):
        d = 1+j%6
        v = cmat((m,d))
        if j%3 == 0: v += 4*cmat((1,d))
        if j%3 == 1: v -= .95*v.mean(axis=0)
        v /= np.linalg.norm(v)
        measures = []
        for i in range(m):
            mat = np.linalg.qr(cmat((d,d)))[0]
            measures.append((mat*rng.random(d))@mat.conj().T)
        p,r,q = read(v,measures)
        assert lower(m,p,r)-2e-12<=q<=1-lower(m,p,1-r)+2e-12
        tests += 1
print("Endpoint realizations including complements:",ends)
print("Complex input and effect tests including cyclic reassignment:",tests)
m=4
for p,r in [(1,1),(.25,1),(0,1),(.99,.99)]:
    print("m=4  p=%.2f  r=%.2f  q in [%.9f, %.9f]"%(p,r,lower(m,p,r),1-lower(m,p,1-r)))
plus = np.ones(m)/sqrt(m)
A = np.outer(plus,plus)
assert all(np.allclose(np.roll(plus,g),plus) for g in range(m))
print("Coherent response to shifted plus vs mixed reset:",np.trace(A@A),np.trace(A)/m)
# Prospective illustration. An i.i.d. binomial reference experiment.
n = 400
q0 = lower(4,.99,.99)
def cdf(k):
    return sum(comb(n,i)*q0**i*(1-q0)**(n-i) for i in range(k+1))
k = next(i for i in range(n+1) if cdf(i)>.01)-1
assert cdf(k)<=.01<cdf(k+1)
print("400 each, first two perfect, flag third count <=",k)
print("Tails %.9f, %.9f. Overall error at most %.9f"%(cdf(k),cdf(k+1),2*.99**n+cdf(k)))

from lists import replay
replay()
