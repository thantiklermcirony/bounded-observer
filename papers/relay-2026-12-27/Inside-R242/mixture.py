"""Test Mixture.md by direct block derivatives and complete spectra."""
import numpy as np
from math import sqrt
rng=np.random.default_rng(24242)
lor=np.diag([1.,-1.,-1.,-1.])
def parts(D,a,T,r):
    # Each term is -weight sqrt(det K)
    yield D[:2],np.zeros((2,2)),r*T,slice(0,2)
    yield D[2:],T*np.eye(2),r,slice(2,4)
    yield D,np.diag([0.,0.,T,T]),1-r,slice(0,4)
def symbol(D,a,T,r,k):
    l=k@lor@k
    A=np.diag([a*l,a*l,0.,0.])
    for d,k0,w,s in parts(D,a,T,r):
        K=k0-d@lor@d.T
        inv=np.linalg.inv(K)
        z=d@lor@k
        A[s,s]+=w*sqrt(np.linalg.det(K))*(l+z@inv@z)*inv
    return A
def exact(D,a,T,r,k,u):
    # Compute determinant coefficients by polynomial interpolation
    # at epsilon = 0,+1,-1. det K(epsilon) is quadratic by the common
    # direction update. The signs of the determinant at +/-1 are immaterial.
    result=a*(k@lor@k)*(u[:2]@u[:2])
    for d,k0,w,s in parts(D,a,T,r):
        def value(e):
            U=d+e*np.outer(u[s],k)
            return np.linalg.det(k0-U@lor@U.T)
        z,p,m=value(0.),value(1.),value(-1.)
        result+=w*((p-m)**2/(16*z)-(p+m)/2+z)/sqrt(z)
    return result
def spectrum(D,a,T,r,n):
    kw=lambda w:np.r_[w,n]
    p0,p1,p2=(symbol(D,a,T,r,kw(w)) for w in (0.,1.,-1.))
    kin=(p1+p2)/2-p0
    assert np.linalg.eigvalsh(kin)[0]>0
    assert np.linalg.eigvalsh(-p0)[0]>0
    assert np.linalg.eigvalsh(p1)[0]>-1e-8
    comp=np.block([[np.linalg.solve(kin,(p2-p1)/2),np.linalg.solve(kin,-p0)],
                   [np.eye(4),np.zeros((4,4))]])
    speeds=np.linalg.eigvals(comp)
    assert max(abs(speeds.imag))<1e-7 and max(abs(speeds))<1.0000001
    return np.sort(speeds.real)
for _ in range(720):
    a,T=np.exp(rng.uniform(-1,1,2))
    r=rng.uniform(.01,.99)
    L=np.exp(rng.uniform(-1.4,1.4,2))
    D=np.zeros((4,4))
    D[:2,1:3]=np.diag(L)
    D[2,0]=sqrt(rng.uniform(.001,.96)*T)
    D[3,3]=sqrt(T)*rng.normal()
    D[2:,1:3]=rng.normal(size=(2,2))*rng.uniform(0.,3.)
    n=rng.normal(size=3)
    n=n/np.linalg.norm(n)
    spectrum(D,a,T,r,n)
    k=np.r_[rng.normal(),n]
    w=rng.normal(size=4)
    y=w@symbol(D,a,T,r,k)@w
    assert np.isclose(y,exact(D,a,T,r,k,w),rtol=1e-7,atol=1e-8)
    h=rng.uniform(-.95,.95)
    boost=np.eye(4)
    boost[0,0]=boost[3,3]=1/sqrt(1-h*h)
    boost[0,3]=boost[3,0]=h*boost[0,0]
    assert np.isclose(y,w@symbol(D@boost,a,T,r,boost@k)@w,rtol=1e-7,atol=1e-8)
print("720 complete tilted spectra, independent determinant derivatives and boost checks passed.")
for _ in range(240):
    lam=rng.uniform(.01,.99)
    area=rng.uniform(.1,5)
    D=np.zeros((4,4))
    D[:2,1:3]=np.eye(2)/sqrt(area)
    v=spectrum(D,1.,1.,lam,np.array([1.,0.,0.]))
    ss=np.sort(v[4:]**2)
    beta=lam*area/(1-lam+lam*area)
    assert max(abs(ss-np.sort([.5,.5,beta,beta])))<1e-8
    assert abs(beta/(1-beta)/area-lam/(1-lam))<1e-10
print("240 area readings with two equal transverse speeds and shear calibration passed.")
D=np.zeros((4,4))
D[:2,1:3]=np.eye(2)
D[2,1]=sqrt(2)
v=spectrum(D,1.,1.,.5,np.array([1.,0.,0.]))
print("Tilt that broke the old law, positive frequencies in the mixture",*(f"{u:.7f}" for u in v[4:]))
# Finite Jensen violation in old model F(l,q)=l*l/2+1/2+l sqrt(1+q*q/2)
def F(l,q):return (l*l+1)/2+l*sqrt(1+q*q/2)
def G(l,s,q):
    return (l*l+s*s+1)/2+sqrt(l*l+s*s+q*q*(s*s+l*l/2))
l,r,e,s,q=1,.1,.002,.002,1
rhs=(1-r)*F(l,0)+r*G(e,s,q/r)
lhs=F((1-r)*l+r*e,q)
assert lhs>rhs
print("Finite compression test for old law. Left %.7f exceeds right %.7f"%(lhs,rhs))
