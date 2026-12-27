"""Four-station reading in three static spherical backgrounds. NumPy only."""
from math import sqrt,log,pi
from itertools import product
import numpy as np

R=(1.15,1.3,1.5,1.8)
def interval(r,model):
    # z is light travel time up to an arbitrary additive constant.
    if model=='RN':
        return 1-1/r, r+2*log(r-1)-1/(r-1), 1.,2.,1.
    if model=='Shell' and r>1.4:
        R0=1.4
        a=sqrt(1-1/R0)
        b=a-.09/R0
        v=(1+a*a)/(2*a)
        w=2*v*b-b*b
        C=R0*(w-b*b)
        f=(w-C/r)**.5
        h=a/b
        z0=R0+log(R0-1)
        z=z0+(r-R0)/(h*w)+C/(h*w*w)*log((w*r-C)/(w*R0-C))
        return h*f,z,w,C,h
    return (1-1/r)**.5,r+log(r-1),1.,1.,1.

def data(model,radii=R):
    rec=[interval(r,model) for r in radii]
    x=np.array([a[0] for a in rec])
    z=np.array([a[1] for a in rec])
    # Use the outer clock for timing and frequency comparison.
    return np.diff(z)*x[-1],np.log(radii),np.log(x/x[-1])

def lower(D,A,X,eps=0.,time=0.):
    # |log radius| and |log lapse| errors at each station are at most eps.
    # Each delay error is at most time. Treat even the outer lapse conservatively.
    assert min(D)>time and eps>=0 and time>=0
    l,m,r=D
    u=A+X
    lo=u[3]-u[2]-4*eps
    hi=u[1]-u[0]+4*eps
    return (min(lo/(r+time),lo/(r-time))-max(hi/(l+time),hi/(l-time))
            +max(0,abs(A[2]-A[1])-2*eps)**2/(m+time))

def integrate(model,radii=R):
    # Independent quadrature in the radial coordinate. Split every jump.
    nn,xw=np.polynomial.legendre.leggauss(36)
    x=interval(radii[-1],model)[0]
    zz=[x*interval(r,model)[1] for r in radii]
    D,A,X=data(model,radii)
    slope=np.diff(A+X)/D
    S=0.
    K=0.
    for i in range(3):
        L,H=radii[i:i+2]
        edges=[L]+([1.4] if model=='Shell' and L<1.4<H else [])+[H]
        for l,h in zip(edges,edges[1:]):
            for y,weight in zip(nn,xw):
                r=(l+h)/2+(h-l)*y/2
                lapse,z,w,C,g=interval(r,model)
                f=lapse/g
                dz=x/(lapse*f)
                W=min((z*x-zz[0])/D[0],1.,(zz[-1]-z*x)/D[2])
                transverse=1./(2*r*r) if model=='RN' else 0.
                scale=(h-l)/2*weight*dz*W
                K+=scale*(1/(r*dz))**2
                S+=scale*2*(lapse/x/r)**2*transverse
    assert abs(S-(slope[2]-slope[0]+K))<2e-12
    assert S>=lower(D,A,X)-1e-12
    return S,K

def main():
    print("Four areal radii",R,"with outer clock normalized to 1")
    for model in ('Vacuum','Shell','RN'):
        D,A,X=data(model)
        est=lower(D,A,X)
        lo=lower(D,A,X,.001,.001)
        S,K=integrate(model)
        print(model,"one-way delays",*(f"{v:.8f}" for v in D))
        print("  nominal lower %.9f robust lower %.9f stress integral %.9f radial square %.9f"%(est,lo,S,K))
        assert (lo>0)==(model=='RN')
        # Minimize at interval corners for individual errors. The analytical
        # lower bound is conservative even when the same data are reused.
        for signs in product([-1,1],repeat=11):
            E=.001*np.array(signs)
            assert lower(D+E[:3],A+E[3:7],X+E[7:])>=lo-1e-12
    rng=np.random.default_rng(260)
    for model in ('Vacuum','Shell','RN'):
        for _ in range(20):
            radii=tuple(sorted(rng.uniform(1.1,2.1,4)))
            integrate(model,radii)
    print("60 extra geometries of the station array and 6144 uncertainty corners checked.")
if __name__=='__main__':main()
