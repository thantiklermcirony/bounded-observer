"""R196. Threshold and finite response constraints in a one-plus-three channel."""
from math import sqrt, hypot, atan
import numpy as np

def w(c,p): return hypot(1,c*p)
def gap(a,b,t):return w(a,3*t)-w(a,t)-2*w(b,t)
def onset(a,b):
    A,B=a*a,b*b
    assert A>B
    return sqrt((5*A-B)/((A-B)*(4*A-B)))

rng=np.random.default_rng(196055)
for _ in range(600):
    b=rng.uniform(.4,3.)
    a=b+rng.uniform(.01,4.)
    cut=onset(a,b)
    assert abs(gap(a,b,cut))<1e-11
    assert gap(a,b,cut*.99)<0<gap(a,b,cut*1.01)
    for t in (cut/2,cut,2*cut):
        if gap(a,b,t)<=1e-11:
            assert 2*t*t*(a-b)<=1/(2*a)+1/b+1e-11
        assert gap(b,a,t)<0
print("600 distinct positive speed pairs. Trial threshold, both signs and finite bound checked.")
print("Speeds 2 vs 1. Equal-share crossing at total momentum %.8f."%(3*onset(2,1)))
P=3.
E=w(2,P)
W=.2
T=w(2,1)+2*w(1,1)
assert T+.75<E-W<E<7
def lower(a,b,q,u):
    return w(a,q)+w(b,(P-q)/2+u)+w(b,(P-q)/2-u)
def root(q,x):
    lo,hi=0.,3.
    for _ in range(65):
        mid=(lo+hi)/2
        if lower(2,1,q,mid)<x:lo=mid
        else:hi=mid
    return (lo+hi)/2
for q in np.linspace(.75,1.25,257):
    assert lower(2,1,q,0)<E-W and lower(2,1,q,3)>E
    for d in np.linspace(0,W/2,6):
        assert root(q,E-d)-root(q,E-W+d)>=(W-2*d)/2-1e-13
# density at least (.30)^2 times a q span of .5 and two signs of u, divided by 2.
density=.045
eta=.02
maxscore=1/(1+density*atan(W/eta)/eta)
center=1/(1+2*density*atan(W/(2*eta))/eta)
print("Band [%.8f, %.8f]. Coupling mass >= %.6f."%(E-W,E,density*W))
print("At width %.3f, all port scores <= %.8f, midpoint <= %.8f."%(eta,maxscore,center))

# Deterministic quadrature check, not a certified error bound.
# Coupling is .3 times exp(-s^2-r^2) on distances s,r *outside* a plateau.
def estimate(b,n):
    t,m=np.polynomial.legendre.leggauss(n)
    X=np.zeros(3)
    shift=0.
    for low,high in [(-5,.75),(.75,1.25),(1.25,7)]:
        q=(low+high)/2+(high-low)*t[:,None]/2
        for l,h in [(0,3),(3,9)]:
            u=(l+h)/2+(h-l)*t[None,:]/2
            weight=2*(h-l)*(high-low)/4*m[:,None]*m[None,:]
            form=.3*np.exp(-np.maximum(0,np.abs(q-1)-.25)**2-np.maximum(0,u-3)**2)
            L=np.hypot(1,2*q)+np.hypot(1,b*((3-q)/2+u))+np.hypot(1,b*((3-q)/2-u))
            for i,x in enumerate((E-W,E-W/2,E)):
                X[i]+=(weight*form**2/((x-L)**2+eta**2)).sum()
            if b==2:shift+=(weight*form**2/(L-E)).sum()
    return 1/(1+X),shift

for b in (1,2):
    coarse,c=estimate(b,240)
    score,h=estimate(b,400)
    assert max(abs(coarse-score))<.005
    assert abs(c-h)<1.e-9
    if b==1:
        assert max(score)<maxscore and score[1]<center
    else:
        assert w(2,3)<3*w(2,1) and h>0
    print("Continuum speed %d. Estimated optimal scores "%b+" ".join("%.3f"%s for s in score))
print("Equal speeds. A bare level near %.6f tunes a true line to %.6f."%(E+h,E))
