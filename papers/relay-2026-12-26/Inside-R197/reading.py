"""Finite-resolution caps for one momentum-independent source; no adjustable bath."""
from math import atan, pi, hypot, sqrt, log
import numpy as np
turn=1.7230645421740476
L=4.5
rho=pi*.09/L
width=1/48
def costs(P):
    lo,hi=0.,P
    for _ in range(72):
        q=(lo+hi)/2
        p=(P-q)/2
        if 4*q/hypot(1,2*q)<p/hypot(1,p):lo=q
        else:hi=q
    return p,hypot(1,2*q)+2*hypot(1,p)-hypot(1,2*P)
def cap(mu,eta):
    x=rho*(atan((mu+width)/eta)-atan(mu/eta))/eta
    return 1/(1+x)
def sharp(mu):
    if -width<=mu<=0:return 0.
    return 1/(1+rho*width/(mu*(mu+width)))

for P in (1.4,1.6,1.7,1.72,turn,1.73,1.735):
    p,mu=costs(P)
    if P==turn:mu=0.
    print("P=%.9f. Gap %+.7f. Exact atom ceiling %.6f. Width 0.01 %.6f. Width 0.001 %.6f."%
          (P,mu,sharp(mu),cap(mu,.01),cap(mu,.001)))
rng=np.random.default_rng(197055)
for P in np.linspace(1.4,1.735,71):
    p,mu=costs(P)
    assert .5<p<1 and mu>-width
    theta=np.arange(256)*pi/128
    u,v=np.cos(theta),np.sin(theta)
    def D(r):
        y,z=p+r*u,p+r*v
        return np.hypot(1,2*(P-y-z))+np.hypot(1,y)+np.hypot(1,z)-hypot(1,2*P)
    assert np.min(D(.5)-mu)>=width
    r=rng.uniform(0,.5,len(theta))
    y,z=p+r*u,p+r*v
    q=P-y-z
    deriv=(u*y/np.hypot(1,y)+v*z/np.hypot(1,z)-4*q*(u+v)/np.hypot(1,2*q))
    assert np.min(deriv-r/6)>-1e-13 and np.max(deriv-9*r)<1e-13
    assert np.min(D(r)-mu-r*r/12)>-1e-13
    for eta in (.001,.01,.05):
        offsets=np.linspace(-.002,.002,25)
        c=[cap(mu-vv,eta) for vv in offsets]
        assert max(c)<=max(c[0],c[-1])+1e-12
print("18176 ray checks. 213 finite-resolution location-error bounds.")

# Two-dimensional radial integration by quadrature in a flat source patch.
z,w=np.polynomial.legendre.leggauss(160)
r=(z+1)/4
def direct(P,n,eta):
    p,mu=costs(P)
    a=np.arange(n)*2*pi/n
    y=p+r[:,None]*np.cos(a)
    z=p+r[:,None]*np.sin(a)
    diff=np.hypot(1,2*(P-y-z))+np.hypot(1,y)+np.hypot(1,z)-hypot(1,2*P)
    return 1/(1+.09*2*pi*(w*r/4)@(1/(diff*diff+eta*eta)).mean(axis=1))

for P in (1.7,1.72,turn,1.73):
    eta=.005
    a=direct(P,384,eta)
    b=direct(P,768,eta)
    limit=cap(costs(P)[1],eta)
    assert abs(a-b)<1.e-6 and a<limit
    print("P=%.7f. Disk-only ceiling estimate %.5f. Proven upper bound %.5f."%(P,b,limit))

# Distinct held-out point of a finite-order bare calibration.
def I(u):return .09*log(1+1/u)
a,b,c=.02,.06,.10
contrast=I(a)-2*I(b)+I(c)
err=.002
slack=sum(err*(1+.09/((x-err)*(1+x-err))) for x in (a,b,b,c))
assert contrast>slack
print("Flat band. Three-point contrast %.8f vs allowance %.8f."%(contrast,slack))
for d in (2,5,9):
    x=np.linspace(.02,.1,d)
    coeff=np.polynomial.polynomial.polyfit(x,[I(z) for z in x],d-1)
    assert max(abs(np.polynomial.polynomial.polyval(x,coeff)-[I(z) for z in x]))<1e-10
    assert abs(np.polynomial.polynomial.polyval(.001,coeff)-I(.001))>.001
print("Analytic interpolation on 2, 5 and 9 settings passes each list and fails at gap 0.001.")
