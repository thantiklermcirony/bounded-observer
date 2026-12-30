"""Finite matrices test the determinant, log budget, variance and delay identities.
All data are synthetic. Gauss quadrature illustrates the integral; proof is analytic.
"""
from math import pi
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad

rng=np.random.default_rng(423)
def herm(n):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    A+=A.conj().T
    return A/np.linalg.norm(A,2)

def bath(m,k,g):
    w=rng.normal(size=(k,m))+1j*rng.normal(size=(k,m))
    B=w*g*np.sqrt(m)/np.linalg.norm(w)
    return np.block([[herm(m),B.conj().T],[B,herm(k)]]),B

def value(H,m,t):
    w,V=np.linalg.eigh(H)
    W=V[:m]
    return (W*np.exp(-1j*w*t))@W.conj().T
def survival(K):
    return np.vdot(K,K).real/len(K)

print('seed=423; real-line integration truncated at [-120,120]')
print('rank  t  normalized log integral / bound, mean version / bound')
for m,k in [(1,4),(2,4),(4,7)]:
    H,B=bath(m,k,.25)
    P=np.diag([1.]*m+[0.]*k)
    Q=np.eye(m+k)-P
    g2=np.vdot(B,B).real/m
    w,V=np.linalg.eigh(H)
    A=V.conj().T@P@V
    assert abs((abs(A)**2*(w[:,None]-w[None,:])**2).sum()-2*m*g2)<1e-11
    J=np.linalg.norm(H,2)
    h=pi/(2*J)
    drift=1-survival(value(H,m,h))
    assert drift>=4*g2*h*h/pi**2-1e-12
    for t in [.5,2.,9.]:
        assert drift<=4*max(1-survival(value(H,m,z)) for z in (t,t+h))+1e-12
        scale=2*pi*g2*t
        def integrand(x,mean=False):
            K=value(H+x*P,m,t)
            v=-2*np.linalg.slogdet(K)[1]/m
            a=-np.log(survival(K))
            assert a<=v+1e-12
            return a if mean else v
        a,b=[quad(integrand,-120,120,args=(mean,),epsabs=1e-9,limit=1200)[0]/scale
             for mean in (False,True)]
        assert -1e-8<=b<=a+1e-10 and a<1.0000001
        print('%3d %5.1f   %.7f   %.7f'%(m,t,a,b))
        y=5000.
        Ky=expm(-1j*t*(H-1j*y*Q))[:m,:m]
        got=-y*np.linalg.slogdet(Ky)[1]/m
        assert abs(got-g2*t)<2e-4
print('large imaginary shift, variance, chord and two-time checks passed')
