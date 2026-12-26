"""Exact solution on a finite region, geometric quadrature, and channel comparisons."""
from math import sqrt, pi, erf, exp
from fractions import Fraction as F
import numpy as np

def normal(x):return (1+erf(x/sqrt(2)))/2

def formula(c,b,T):
    return pi*c**3*T**4*(1-(b/c)**2)**2/24

def intersection(r,R,d):
    if r+R<=d:return 0.
    if abs(R-r)>=d:return 4*pi*min(r,R)**3/3
    # Two spherical caps from the plane of intersection.
    x=(r*r-R*R+d*d)/(2*d)
    h,k=r-x,R-(d-x)
    return pi/3*(h*h*(3*r-h)+k*k*(3*R-k))

def lens(c,b,T):
    # Exact on each polynomial segment up to floating-point arithmetic.
    z=T/2
    g=z*b/c
    nodes,weights=np.polynomial.legendre.leggauss(6)
    volume=0.
    for l,r in ((-z,-g),(-g,g),(g,z)):
        for t,w in zip((l+r)/2+nodes*((r-l)/2),weights):
            volume+=(r-l)/2*w*intersection(c*(z+t),c*(z-t),b*T)
    return volume

def evidence(b,mode):
    # full spacetime data, gain 3/(2 pi) per channel
    T=2/sqrt(1-b*b) if mode==0 else 2
    channels=[(1,1),(1,2),(2,2)][mode]
    return T,[normal(sqrt(3*formula(c,b,T)/(2*pi))) for c in channels]

def finite_energy():
    # Each field f=1 to radius 5 then f=6-r through radius 6.
    I=F(5**3,3)+sum(c*F(6**(j+3)-5**(j+3),j+3) for j,c in enumerate([36,-12,1]))
    K=F(6**3-5**3,3)
    # Shared and split action bounds divided by 4*pi, two fields.
    print("Action / (4 pi)   shared",2*(2*I+K)," split and relay",2*(2*I+F(5,2)*K))

def experiments():
    rng=np.random.default_rng(7217)
    n=200000
    # Equal-prior decision with adaptive allocation of the second measurement.
    # Allocation depends only on the first report. The last spends the remainder.
    signs=rng.choice([-1.,1.],n)
    B=1.5625
    first=.25
    p=np.full(n,first)
    rem=np.full(n,B)
    score=np.zeros(n)
    for j in range(3):
        y=signs*np.sqrt(p)+rng.standard_normal(n)
        score+=y*np.sqrt(p)
        rem-=p
        if j==0:p=np.where(abs(y)>.65,.875,.1875)
        elif j==1:p=rem.copy()
    assert np.all(rem==0)
    correct=np.mean(signs*score>0)
    ref=normal(sqrt(B))
    assert abs(correct-ref)<.004
    print("Adaptive reading %.4f  optimum %.4f"%(correct,ref))
    # Signal-bearing two quadratures versus two noise-only quadratures.
    mu=2.5
    z=rng.normal(size=(n,4))
    phase=rng.uniform(-pi,pi,size=n)
    z[:,0]+=mu*np.cos(phase)
    z[:,1]+=mu*np.sin(phase)
    correct=np.mean((z[:,:2]**2).sum(axis=1)>(z[:,2:]**2).sum(axis=1))
    ref=1-.5*exp(-mu*mu/4)
    assert abs(correct-ref)<.004
    print("Unknown phase %.4f  quadrature prediction %.4f"%(correct,ref))

if __name__=='__main__':
    finite_energy()
    for i in range(100):
        b=i/100
        for c in (1,2):
            for T in (2.,2/sqrt(1-b*b)):
                assert abs(lens(c,b,T)/formula(c,b,T)-1)<1e-10
    print("400 spherical intersection checks passed.")
    print("b       common     split 1    split 2    relay")
    for b in (0,.5,.75,.9,.95,.99,.999):
        a,d,r=[evidence(b,j)[1] for j in range(3)]
        print("%.3f   %.6f   %.6f   %.6f   %.6f"%(b,a[0],*d,r[0]))
    experiments()
