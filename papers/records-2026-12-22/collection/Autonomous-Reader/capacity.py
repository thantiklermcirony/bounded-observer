"""Energy, commutator and capacity. Spherical tests and a nonuniform reference chart."""
import numpy as np
from math import sqrt, sin, tan, sinh, tanh, pi
from scipy.integrate import quad
from scipy.linalg import eigh

def S(r,K):
    if K==0:return r
    k=sqrt(abs(K))
    return (sinh(k*r) if K<0 else sin(k*r))/k

def inv(r,K):
    if K==0:return 1/r
    k=sqrt(abs(K))
    return k/(tanh(k*r) if K<0 else tan(k*r))
def cap(a,b,K):return 4*pi/(inv(a,K)-inv(b,K))
def area(r,K):return 4*pi*S(r,K)**2

def discrete(K):
    rr=np.arange(4,61)/20
    ea,eb=16,36
    a,b=rr[ea],rr[eb]
    # Anchor the last node. The inner end has zero flux.
    inc=np.diff(np.eye(len(rr)),axis=0)[:,:-1]
    L=inc.T@np.diag([cap(l,r,K) for l,r in zip(rr,rr[1:])])@inc
    u=np.zeros(len(rr)-1)
    u[:ea+1]=1
    sl=slice(ea+1,eb)
    u[sl]=np.linalg.solve(L[sl,sl],-L[sl,:ea+1]@u[:ea+1])
    cost=u@L@u
    assert abs(cost/cap(a,b,K)-1)<1.e-12
    f=L@u/cost
    assert np.max(abs(f[sl]))<2.e-12
    # An inhomogeneous positive inverse inertia. Capacity does not fix it.
    B=(1+.2*np.sin(rr[:-1]))/(.05*np.array([area(r,K) for r in rr[:-1]]))
    rB=np.sqrt(B)
    om2,V=eigh((rB[:,None]*L)*rB[None,:])
    om=np.sqrt(om2)
    h=V.T@(u/rB)
    g=V.T@(rB*f)
    vu=.5*om@h**2
    vf=.5*(1/om)@g**2
    kf=.5*(1/om2)@g**2
    assert abs(2*cost*kf-1)<1.e-12 and abs(g@h-1)<1.e-12
    # Direct time response and symmetric energy differences in the original chart.
    q=np.cos(rr[:-1])
    change=lambda d:.5*((q+d*u)@L@(q+d*u))
    work=(change(.2)+change(-.2)-2*change(0))/.2**2
    assert abs(work/cost-1)<1.e-11
    comm=lambda t:sum(h*h*om*np.sin(t*om))/t
    print("curvature %+.2f   cost/8 %.9f   kick/8 %.9f   commutator/8 %.9f %.9f"%
          (K,cost/8,work/8,comm(1.e-3)/8,comm(1.e-5)/8))
    assert abs(comm(1.e-5)/cost-1)<1.e-6
    for sig in (.3,.03,.003):
        lower=max(0,1-4*sig**2*vf)**2/(16*kf)
        upper=cost/8*(1-sig**2/vu)**2
        z=om**.5*h/sqrt(2*vu)
        s=sig/sqrt(vu)
        # Covariances of canonical, frequency-normalized mode pairs.
        pq=np.eye(len(h))/2+(s*s-1)*np.outer(z,z)/2
        qq=np.eye(len(h))/2+(s**-2-1)*np.outer(z,z)/2
        en=.5*om@np.diag(qq+pq-np.eye(len(h)))
        assert abs(sqrt(om2[0]))>0 and abs(en*sig**2/upper-1)<1.e-9
        assert abs(2*vu*(z@pq@z)-sig**2)<1.e-11
        assert lower<=upper<=cost/8
        print("   sigma %.3f   scaled energy lower %.8f  constructed %.8f"%(sig,lower,upper))

for curvature in (-.25,0,.25):
    discrete(curvature)

# Same spatial quadratic energy on a negatively curved ball and an inhomogeneous flat one.
K=-.25
D=lambda r:(S(r,K)/r)**2
a,b=1.,2.
Rflat=quad(lambda r:1/(4*pi*r*r*D(r)),a,b)[0]
time=quad(lambda r:1/sqrt(D(r)),a,b)[0]
assert abs(Rflat*cap(a,b,K)-1)<1.e-12
print("curved / flat baseline %.8f   matched variable material %.8f"%
      (cap(a,b,K)/cap(a,b,0),1/(Rflat*cap(a,b,0))))
print("radial transit: curved %.8f, flat variable material %.8f"%(b-a,time))
for h in (.05,.005,.0005):
    q=(2*h)/(1/cap(a,b+h,K)-1/cap(a,b-h,K))
    print("h %.4f   recovered area %.7f   target %.7f"%(h,q,area(b,K)))
assert abs(q/area(b,K)-1)<1.e-6
# Quantum cost of resolving the conservative charge gap in one direct reading.
a,b=4.1,4.25
tau=sqrt(4747)
x=.001*tau
sigma=2.e-5*(x*(1-.000096))**2/tau
print("t_s %.7f   x %.7f   target sigma %.7g   coefficient %.8f"%(tau,x,sigma,cap(a,b,0)/8))
for eps in (.02,.001,.00001):
    Kmax=(1/(a-eps)-1/(b+eps))/(8*pi)
    n=3/(4*pi)*(1/(a**3-(a-eps)**3)+1/((b+eps)**3-b**3))
    vf=sqrt(Kmax*n/2)
    low=max(0,1-4*sigma**2*vf)**2/(16*Kmax)
    print("shell %.5g   scaled lower %.9g   energy lower %.8g"%(eps,low,low/sigma**2))
    assert 0<low<=cap(a,b,0)/8
print("upper energy %.8g    background clock energy in ball %.8g"%(
       cap(a,b,0)/8/sigma**2,4747*2*pi*b**3/3))
assert low/sigma**2>9.e19
