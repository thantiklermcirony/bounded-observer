"""Continuous densities, exact real time averaging and a low frequency confound."""
import numpy as np
from scipy.integrate import quad
def phi(t,m,a): # Gamma(a, scale=1) shifted by m, with no atom
    return np.exp(1j*m*t)*(1-1j*t)**(-a)
def lap(s,m,a):return np.exp(-s*m)/(1+s)**a
def integral(s,m,a):
    def piece(t,imag):
        w=2*s/(np.pi*(s*s+t*t))
        z=(1-1j*t)**(-a)
        return w*(z.real if not imag else -z.imag)
    if m==0:return quad(piece,0,np.inf,args=(False,),epsabs=1e-12)[0]
    return sum(quad(piece,0,np.inf,args=(i,),weight=q,wvar=m,epsabs=1e-12,limlst=250)[0]
               for i,q in enumerate(['cos','sin']))
for s in [.125,.5,1.,2.,4.,8.]:
    for m,a in [(0,1.5),(1.,2.3),(1.7,1.1)]:
        assert abs(integral(s,m,a)-lap(s,m,a))<2.e-11
print("18 direct Cauchy averages match the spectral calculation.")
def estimate(s,p):return -np.log(p)/s
print("s       unlabelled  symmetry-projected    with one part in a million leakage")
for s in (1.,4.,8.,16.,32.,64.,128.,512.):
    a,b=lap(s,0,1.5),lap(s,1.,2.3)
    print("%3d    %10.6f       %10.6f               %10.6f"%(s,estimate(s,.5*(a+b)),
          estimate(s,b),estimate(s,1.e-6*a+(1-1.e-6)*b)))
assert estimate(512,b)>1 and estimate(512,b)<1.03 and estimate(512,1.e-6*a)<.05
t=np.linspace(0,500,5001)
signals=np.column_stack((phi(t,0,1.5),phi(t,1.,2.3)))
# Two overlaps, with and without a sign reversal in the symmetry dictionary.
base,flip=(signals@np.array([[.5,.5],[.5,-.5]])).T
assert max(abs(base-flip-signals[:,1]))<1e-12
leak=1.e-6*signals[:,0]+(1-1.e-6)*signals[:,1]
assert max(abs(leak-signals[:,1]))<=2.e-6
print("Two real-time settings separate the classes on 5001 times. A tiny error changes the limit.")
