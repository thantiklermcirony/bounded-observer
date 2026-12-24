"""Kinematic test for unobserved partners. No astrophysical detection."""
import numpy as np
from math import ceil, log, sqrt
def edge(m,d): return d*(2*m+d)/(2*(m+d))
def shape(m,d):
    M=m+d
    u=edge(m,d)
    def f(E): return (E*(u-E)/(1-2*E/M))**3
    return f
a,w=np.polynomial.legendre.leggauss(128)
x=(1+a)/2
w=w/2
def mean(m,d):
    e=edge(m,d)*x
    p=shape(m,d)(e)*w
    return (p@e)/sum(p)
def arbitrary(m,d,xi):
    # Rectangular coordinates E=u x and F=u-E+t*(T(E)-(u-E)).
    M=m+d
    u=edge(m,d)
    E=u*x[:,None]
    width=(u-E)*2*E/(M-2*E)
    F=u-E+width*x[None,:]
    s=2*M*(E+F-u)
    mat=w[:,None]*w[None,:]*width*s**2*(1+xi*((E-F)/M)**2)**2
    assert s.min()>0 and s.max()<=d*d*(1+1e-12)
    assert np.min(4*E*F-s)>-1e-13
    ebar=(mat*E).sum()/mat.sum()
    fbar=(mat*F).sum()/mat.sum()
    assert abs(ebar-fbar)<1e-11
    assert u<=2*ebar<=d
    if xi==0: assert abs(ebar-mean(m,d))<2e-12
    return ebar
for r in (1.5,4.5):
    m=r/3
    rmin=r*((sqrt(r)+sqrt(2))/(sqrt(2*r)+1))**2
    assert abs(edge(sqrt(r/2),r)/edge(sqrt(r/2),1)-rmin)<2e-14
    print('branch %.1f, minimal mass %.6f, min kinematic end ratio %.8f'%(r,m,rmin))
    for mass in np.geomspace(m,1000,32):
        assert rmin-1e-13 <= edge(mass,r)/edge(mass,1) < r
        for xi in (0,-2,100):
            for xj in (0,100):
                R=arbitrary(mass,r,xi)/arbitrary(mass,1,xj)
                assert (0.9375 <= R <= 2.25 if r==1.5 else 2.8125 <= R <= 5.625)
    # Means distorted by unmatched redshift distributions
    R=mean(m,r)/mean(m,1)
    print('contact mean ratio %.8f. Ratio for twice as much redshift factor on A: %.8f'%(R,2*R))
    # Same detector or redshift gain for both tags, independently sampled.
    rng=np.random.default_rng(93)
    n=12000
    def sample(d):
        u=edge(m,d)
        f=shape(m,d)
        E=rng.uniform(0,u,6*n)
        keep=rng.random(E.shape)*f(d/2)<f(E)
        assert keep.sum()>=n
        return E[keep][:n]*rng.uniform(.25,.75,n)
    p=sample(r); q=sample(1)
    print('one synthetic run with matched gains, 12000 per tag, ratio %.5f'%(np.mean(p)/np.mean(q)))
    assert (np.mean(p)>2.5*np.mean(q)) == (r==4.5)
    margin=(1/12 if r==1.5 else 5/32)*.5
    needed=ceil((r*r+2.5**2)*log(100)/(2*margin**2))
    print('1 percent uniform one-sided bound, needed per tag:',needed)
    assert needed<=12000
print('384 weighted angular-law comparisons, recoil and contact checks. PASS')
