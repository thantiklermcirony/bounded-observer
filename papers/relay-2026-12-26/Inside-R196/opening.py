"""R196. Opening of the lowest three-particle channel. Independent minimization."""
from math import hypot, sqrt
from random import Random
def exact(a,b,M=1.,m=1.):
    R=(b/a)**2
    if M==m:
        z=2/(1+sqrt(1+4*R))
    else:
        l,h=0.,M/m
        for _ in range(75):
            z=(l+h)/2
            if z*z*(1+R*(1+z))<(M/m)**2:l=z
            else:h=z
    p=m*sqrt((1+z)/(a*a-b*b))
    q=R*z*p
    return q+2*p,q,p

# Minimize the original convex objective by its derivative at fixed P.
def cost(P,a,b,M=1.,m=1.):
    l,h=0.,P
    for _ in range(64):
        q=(l+h)/2
        p=(P-q)/2
        if a*a*q/hypot(M,a*q)<b*b*p/hypot(m,b*p):l=q
        else:h=q
    return hypot(M,a*q)+2*hypot(m,b*p),q

def gap(P,*args):
    a,b,M,m=args
    return cost(P,*args)[0]-hypot(M,a*P)

def measured(*args):
    lo,hi=0.,1.
    while gap(hi,*args)>0:hi*=2
    for _ in range(54):
        mid=(lo+hi)/2
        if gap(mid,*args)>0:lo=mid
        else:hi=mid
    return mid
rng=Random(196001)
errors=[]
for i in range(450):
    b=rng.uniform(.3,4.)
    a=b*rng.uniform(1.005,6.)
    M,m=(1.,1.) if i<225 else (10**rng.uniform(-1,1),10**rng.uniform(-1,1))
    args=a,b,M,m
    P,q,p=exact(*args)
    F,x=cost(P,*args)
    assert abs(x-q)<1.e-10*P
    assert abs(F-hypot(M,a*P))<1.e-12*F
    assert gap(.999*P,*args)>0>gap(1.001*P,*args)
    errors.append(abs(measured(*args)/P-1))
assert max(errors)<1.e-10
print("450 optimized thresholds matched by independent nested bisection to relative error below 1e-10.")
for case in ((2,1,1,1),(2,1,2,1),(2,1,1,2),(1.01,1,1,1)):
    P,q,p=exact(*case)
    print("a=%g b=%g M=%g m=%g. Opening %.9f. Recoil %.9f. Each emitted %.9f."%(*case,P,q,p))
P,q,p=exact(2,1)
T=3*sqrt(19/45)
print("First opening %.5f%% below equal sharing."%(100*(1-P/T)))
for P in (1.7,1.8,1.94,2.,3.):
    print("P=%.2f. Minimum minus line %+.7f. Equal sharing minus line %+.7f."%
          (P,gap(P,2,1,1,1),hypot(1,2*P/3)+2*hypot(1,P/3)-hypot(1,2*P)))
