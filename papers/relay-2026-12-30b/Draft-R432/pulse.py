"""Signed time distributions, Chebyshev exactness and the bounded star."""
import math
import numpy as np
from numpy.polynomial import chebyshev as cheb
from numpy.polynomial.legendre import leggauss

# Variable r=t/h. Measure g here is h times the push-forward under t -> r.
def rule(d,n=100):
    a=1/(8*d*d)
    r,p=leggauss(n)
    s=a*(1+r)/2
    j=np.arange(d+1)
    x=s[:,None]+(1-a)*(1-np.cos(np.pi*j/d))/2
    signs=(-1.)**j
    # Differentiate each cardinal product at zero.
    c=np.empty_like(x)
    for k in j:
        delta=np.delete(x,k,axis=1)
        lag=np.prod(-delta/(x[:,k,None]-delta),axis=1)
        c[:,k]=-lag*np.sum(1/delta,axis=1)
    assert (c*signs<0).all()
    assert np.max(abs(c.sum(axis=1)))<1e-9
    for k in range(d+1):
        poly=np.zeros(k+1)
        poly[k]=1
        value=cheb.chebval(1-2*x,poly)
        np.testing.assert_allclose((value*c).sum(axis=1),-2*k*k,atol=2e-9)
    mass=(abs(c)*p[:,None]/2).sum()
    assert 2*d*d<=mass+1e-10 and mass<3*d*d
    return x.flatten(),(c*p[:,None]/2).flatten(),mass

def residual(x,y,z):
    # Integral of w*exp(iz r) by integrating the derivative measure.
    obs=(np.expm1(1j*z[:,None]*x)@y)/(1j*z)
    return np.max(abs(obs-1)*np.hypot(1,z))

print("dimensionless frequency at most 0.5, average absolute node mass")
print("order     mass          maximum probe error      one-probe upper bound")
for d in [1,2,3,4,5,6,8,10,14,20]:
    x,y,m=rule(d)
    # Nonzero central flip frequencies for 9 leaves, h=1/(4J), J=(2^9-1)/2^10.
    z=np.arange(1,512)/(2*511)
    e=residual(x,y,z)
    limit=1.5*d*d*2**(-d)*math.hypot(1,(d+1)/2)
    assert e<=limit
    print(f"{d:5d} {m:12.5f}         {e:12.6e}            {limit:12.6e}")
print("10 orders, 100 shifts each. All polynomial tests passed.")
print("The last rows reach floating-point cancellation. The analytic bound does not rely on it.")
print("Sufficient trial count example, threshold theta=0.01, failure risk 0.05.")
for n in [10,100,1000]:
    d=1
    while 3*n*(1.5*d*d*2**(-d))**2*(1+(d+1)**2/4)>.01/4:
        d+=1
    trials=32*(78*n*d**4)**2*math.log(40)/.01**2
    print(f"spins {n:4d}  degree {d:2d}  trials {trials:.2e}")
print("Fixed score tolerance. Prediction tolerance also depends on the target and horizon.")
