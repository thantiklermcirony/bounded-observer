"""Finite-N radial-basis evolution, without a Gaussian tangent approximation."""
import numpy as np
import math
from scipy.integrate import solve_ivp
from scipy.special import gammaln
from response import solve,read,predictions
def start(N,u,m):
    z=u/math.sqrt(N)
    s=math.sqrt(1+z*z)
    w=z/(1+s)
    n=np.arange(m)
    logc=.5*(gammaln(n+3*N)-gammaln(3*N)-gammaln(n+1)+3*N*math.log1p(-w*w))
    base=np.exp(logc+n*math.log(abs(w)))*np.array([1,1j,-1,-1j])[n%4]
    assert abs(np.linalg.norm(base)-1)<1.e-10
    return np.stack([base,base.conj()])
def clock(N,lam,m,af=3,u=.5,tol=2.e-11):
    # columns grouped in [clock sign, field sign, oscillator pair number]
    kap=1+np.array([1.,-1.])*lam/math.sqrt(N)
    assert min(kap)>0
    n=np.arange(m)
    weights=np.sqrt((n+1.)*(n+3*N))
    data=np.tile(start(N,u,m),(2,1,1))
    def rhs(a,q):
        r=q.reshape(2,2,m)
        freq=4*N*np.sqrt(3+2.*n/N+kap[:,None]*a)
        # subtract the same arbitrary scalar from all arms
        out=-1j*(freq-4*N*math.sqrt(3+a))[:,None,:]*r
        out[:,:,1:]+=weights[None,None,:-1]*r[:,:,:-1]/a
        out[:,:,:-1]-=weights[None,None,:-1]*r[:,:,1:]/a
        return out.ravel()
    run=solve_ivp(rhs,[1,af],data.ravel(),rtol=tol,atol=tol*1.e-2/math.sqrt(m),method="DOP853")
    assert run.success
    result=run.y[:,-1].reshape(2,2,m)
    err=np.max(abs(np.linalg.norm(result,axis=2)-1))
    edge=max(abs(run.y[m-1::m,:]).ravel())*weights[-1]*math.log(af)
    value=np.sum(result[0]*result[1].conj(),axis=-1)
    return value,.5+.25*abs(value[0]-value[1]),err,edge
if __name__=="__main__":
    T=read(solve(3,tangent=True)(3))
    print("A=3. Finite N. Optimal qubit phase, central calibration, visibility +/-, mean, upper limit.")
    for N in (4,16,64):
        z=.5/math.sqrt(N)
        diff=solve(3,z)(3)[3]-solve(3,-z)(3)[3]
        upper=.5*(1+math.sqrt(1-(1+z*z)**(-3*N)))
        for l in (1.,2.5):
            if N<=l**2: continue
            m=100+9*N+int(50*math.sqrt(N))
            r=clock(N,l,m)
            witness=clock(N,l,m+100,tol=4.e-12)
            assert max(abs(r[0]-witness[0]))<2.e-8
            assert r[2]<1.e-8 and r[3]<1.e-6
            rotation=np.exp(2j*l*math.sqrt(N)*T[0])
            calibrated=.5+.25*((r[0][0]-r[0][1])*rotation).imag
            ideal=.5+.5*abs(math.sin(l*math.sqrt(N)*diff))
            print("%2d %.1f %4d"%(N,l,m),*("%.7f"%v for v in [r[1],calibrated,*abs(r[0]),ideal,upper]))
    for l in (1.,2.5):
        ideal,corr,v=predictions(T,l)
        print("limit %.1f  %.7f  %.7f  %.7f"%(l,corr,v,ideal))
