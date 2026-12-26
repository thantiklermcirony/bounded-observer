"""R198. Published neutron decay branching fractions and a finite-band test.
Requires NumPy. All energies in keV. All generated observations are marked.
"""
from math import pi, log, sqrt, hypot, atanh
import numpy as np

# Rounded inputs and RDK I/II source locations are listed in Evidence.md.
alpha=1/137.036
mass=511.
delta=1293.33
# detector, k_low, k_high, measured fraction, stat, syst, combined, published theory
runs=[("RDK II APD",.4,14.,.00582,.00023,.00062,None,.00515),
      ("RDK II BGO",14.1,782.,.00335,.00005,.00015,None,.00308),
      ("RDK I corrected",19.,313.,.00309,None,None,.00032,.00259)]
def angular(beta,mu,x=0.):
    z=1-beta*mu
    return (1+x)*beta**2*(1-mu**2)/z**2+x**2/z
def mean(beta,x=0.):
    a=np.arctanh(beta)/beta
    return 2*(a-1)*(1+x)+x*x*a
def integrate(low,high,n):
    t,w=np.polynomial.legendre.leggauss(n)
    t=(t+1)/2
    w=w/2
    def electrons(k):
        limit=np.sqrt((delta-k)**2-mass**2)
        p=limit*t
        E=np.hypot(p,mass)
        y=limit*w*p*p*(delta-k-E)**2
        return p/E,k/E,y
    v,x,y=electrons(0.)
    born=y.sum()
    width=log(high/low)
    coeff=alpha/pi*(mean(v)*y).sum()/born
    # Integrate photon energy using d(log k). Electron integral at fixed k.
    v,x,y=electrons((low*np.exp(width*t))[:,None])
    def rate(kernel):
        return alpha/pi*width*(w@(kernel*y).sum(axis=1))/born
    return coeff*width,rate(mean(v)),rate(mean(v,x))
u,w=np.polynomial.legendre.leggauss(96)
for v in np.linspace(.01,.92,47):
    for x in (0.,.05,.3,1.):
        assert abs(w@angular(v,u,x)/2-mean(v,x))<1.e-12
    for mu in (.1,.45,.9):
        a=sqrt(angular(v,mu))
        b=sqrt(angular(v,-mu))
        assert abs((a-b)/(a+b)-v*mu)<1.e-14
    gamma=1/sqrt(1-v*v)
    assert abs(np.arccosh(gamma)/np.sqrt(1-1/gamma**2)-atanh(v)/v)<2.e-12
print("188 angular integrations, 141 opposite-direction tests, 47 rapidity identities passed.")
print("Fractions per 1000 decays. Residuals divide by quoted experimental uncertainty alone.")
for label,lo,hi,obs,stat,syst,sig,theory in runs:
    if sig is None:sig=hypot(stat,syst)
    soft,phase,finite=integrate(lo,hi,128)
    a=integrate(lo,hi,64)
    assert max(abs(x-y) for x,y in zip(a,(soft,phase,finite)))<2.e-10
    print("%s %.1f-%.1f keV. Measured %.4f +/- %.4f, published theory %.4f."%(
        label,lo,hi,obs*1000,sig*1000,theory*1000))
    print("  Soft %.5f. Phase space only %.5f. Finite %.5f. (Data-model)/error soft %.3f, finite %.3f."%(
        1.e3*soft,1.e3*phase,1.e3*finite,(obs-soft)/sig,(obs-finite)/sig))
    if lo==.4:
        print("  Leading coefficient per log bandwidth %.9f."%(soft/log(hi/lo)))
    # Positive photon recoil reduces the frozen soft phase volume.
    assert 0<phase<soft and finite>phase

# Mirrored electron directions (+/-) and photon directions (+/-). At fixed
# electron energy the band factors can be integrated before angular inversion.
def weights(E,lo,hi):
    assert hi<delta-E
    z,w=np.polynomial.legendre.leggauss(48)
    k=lo*np.exp(log(hi/lo)*(z+1)/2)
    y=w*log(hi/lo)/2*(delta-E-k)**2
    return y@(1+k/E),y@(k/E)**2
def inverse(C):
    L=.25*(np.log(C[0,0])+np.log(C[1,1])-np.log(C[0,1])-np.log(C[1,0]))
    return np.tanh(L/2)
def simulated(E,mu,gains):
    v=sqrt(1-(mass/E)**2)
    m=mu*np.array([[1,-1],[-1,1]])
    A=angular(v,m)
    B=1/(1-v*m)
    (a,b),(c,d)=[weights(E,*band) for band in ((.4,14.),(80.,150.))]
    h=a*d-b*c
    assert h>0
    X=gains*(a*A+b*B)
    Y=gains*(c*A+d*B)
    corrected=(d*X-b*Y)/h
    assert np.allclose(corrected,gains*A,rtol=1.e-12,atol=1.e-12)
    assert abs(inverse(corrected)-v*mu)<1.e-12
    # Correct one band directly if speed versus energy is already assumed.
    xi=d/(c*v*v*(1-mu*mu)+d)
    assert abs(inverse(Y)-np.tanh(atanh(v*mu)-.5*atanh(xi*v*mu)))<1.e-12
    assert inverse(Y)<v*mu
    # Third-band check without fitting its counts.
    e,f=weights(E,30.,55.)
    Z=gains*(e*A+f*B)
    pred=e*corrected+f*(a*Y-c*X)/h
    assert np.allclose(pred,Z,rtol=1.e-12,atol=1.e-12)
    bad=Z.copy()
    bad[1,0]*=1.01
    assert abs(np.max(abs(bad/pred-1))-.01)<1.e-12
    return v*mu,inverse(X),inverse(Y),inverse(corrected)
rng=np.random.default_rng(198)
for _ in range(100):
    gains=np.outer(10**rng.uniform(-1,1,2),10**rng.uniform(-1,1,2))
    simulated(rng.uniform(560,1100),rng.uniform(.1,.95),gains)
print("100 synthetic two-band inversions and held-out third bands passed. 1% gain change detected.")
print("At E=800 keV and mu=0.7, true %.8f. Low %.8f. High %.8f. Corrected %.8f."%
      simulated(800.,.7,np.outer([.2,1.9],[.25,1.6])))
