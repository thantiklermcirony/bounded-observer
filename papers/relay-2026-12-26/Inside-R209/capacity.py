"""Independent checks on local phase, Gaussian energy and delayed binary readout."""
from math import pi, exp, sqrt, cos, sin, log
from scipy.integrate import quad
from scipy.special import ndtr
import numpy as np
def integ(f):return quad(f,-11,11,epsabs=2.e-11,limit=500)[0]
def density(z):return exp(-z*z/2)/sqrt(2*pi)
for q in [1,2,3,5]:
    for trig in [cos,sin]:
        assert abs(integ(lambda z:density(z)*trig(2*pi*q*ndtr(z))))<2e-11
    result=integ(lambda z:density(z)*(2*pi*q*density(z))**2)
    assert abs(result-2*pi*q*q/sqrt(3))<2e-10
    print("Phase power %d, mean number %.8f"%(q,result))
# Product norm and energy via a quadrature in the normalized Gaussian oscillator.
z,w=np.polynomial.hermite_e.hermegauss(300)
w=w/sqrt(2*pi)
h=np.exp(2j*pi*ndtr(z))
f0,f1=np.ones_like(z),z
p=[abs(w@(h*f0))**2,abs(w@(h*f1))**2]
for n in range(2,110):
    f0,f1=f1,(z*f1-sqrt(n-1)*f0)/sqrt(n)
    p.append(abs(w@(h*f1))**2)
assert abs(sum(p)-1)<1e-8
assert abs(np.arange(len(p))@p-2*pi/sqrt(3))<2e-7
print("110 oscillator probabilities check the phase-energy relation.")
print("Universal delayed decision error bound %.9f"%ndtr(-7/4))
rng=np.random.default_rng(209)
worst=0.
for n in range(600):
    # Finite spectral samples with RMS frequency D, rescaled to D=1.
    omega=np.exp(rng.uniform(-5,5,60))
    prob=rng.dirichlet(np.ones(len(omega)))
    omega=omega/sqrt(prob@omega**2)
    a=2*sqrt(2)
    t=(n%21)/40
    mean=a*(prob@np.cos(t*omega))
    noise=sqrt((prob@omega)/2)
    assert mean>=7*a/8-1e-13 and noise<=sqrt(.5)+1.e-12
    assert 1/(prob@(1/omega))<=1+1.e-12
    err=max(ndtr(-7*a/(16*noise)),ndtr((7*a/16-mean)/noise))
    assert err<=ndtr(-7/4)+1.e-12
    worst=max(worst,err)
print("600 finite spectral mixtures obeyed the bound. Largest sampled error %.7f"%worst)
# Arbitrarily bad performance outside the time window.
assert ndtr((7*a/16-a*cos(pi/2))/sqrt(.5))>.95
print("Control: a single frequency at a quarter period loses the mean shift.")
for betaB in [.125,.5,1,3]:
    # Poisson summation gives an independent check of the two-sided theta sum.
    def theta(t):return 1+2*sum(exp(-t*j*j) for j in range(1,45))
    x=2*betaB
    assert abs(theta(x)-sqrt(pi/x)*theta(pi*pi/x))<1e-12
    print("beta B %.3f   log nuclear norm per band at least %.7f"%(betaB,.5*log(theta(x))))
