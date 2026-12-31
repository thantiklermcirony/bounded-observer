"""Heat sum in two splittings, spherical eigenvalues and the quadratic lattice sign."""
from math import pi,cos,sin,sqrt,log
import numpy as np
from scipy.special import exp1,erfc
from scipy.integrate import quad
from itertools import product
n=np.array([p for p in product(range(-7,8),repeat=3) if any(p)],float)
q=(n*n).sum(1)
def rest(x,T):
    r=float(x@x)
    # Central image after removing -4pi log |x|, by the convergent E1 series.
    v=r/(4*T)
    term=1.
    total=log(4*T)-np.euler_gamma
    for j in range(1,60):
        term*=-v/j
        total-=term/j
    images=2*pi*np.sum(exp1(np.sum((x-2*pi*n)**2,axis=1)/(4*T)))
    tail=erfc(np.sqrt(T*q))/q**1.5+2*sqrt(T/pi)*np.exp(-T*q)/q
    return 2*pi*total+images-4*T**1.5/(3*sqrt(pi))+np.cos(n@x)@tail
a=.5-np.sum(np.exp(-pi*q)/(6*pi*q)+erfc(np.sqrt(pi*q))/(6*np.sqrt(q)))
assert .468<a<.5
C=rest(np.zeros(3),pi)
assert abs(C-rest(np.zeros(3),1.5))<1e-11
e=0.
worst=0.
for n0 in ((1,0,0),(1,2,0),(1,1,1),(7,-11,9)):
    u=np.array(n0)/np.linalg.norm(n0)
    for r in (.02,.05,.2,.7,1.,1.4,2.,2.5,3.):
        y=rest(u*r,pi)
        e=max(e,abs(y-rest(u*r,1.5)))
        worst=max(worst,abs(y-C-a*r*r)/r**4)
assert e<1e-11 and worst<.05
print("a %.10f  C %.10f  36 green comparisons within 1e-11"%(a,C))
print("largest sampled fourth remainder ratio %.8f"%worst)
for j in range(1,11):
    def integrand(t):
        return -2/pi*log(2*sin(t/2))*sin((j+1)*t)*sin(t)/(j+1)
    y=quad(integrand,0,pi,epsabs=1e-13,epsrel=1e-11)[0]
    assert abs(y-1/(j*(j+1)*(j+2)))<1e-11
    print("j %2d  %.10f"%(j,y))