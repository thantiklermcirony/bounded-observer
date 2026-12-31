"""Random waits, real channels and a nonstationary counterexample. Synthetic."""
import numpy as np
from scipy.linalg import expm
from scipy.special import gammainc

rng=np.random.default_rng(50402)
I=np.eye(2)
R=np.array([[0.,-1.],[1.,0.]])
Z=np.diag([1.,-1.])
J=np.kron(R,I)
K=np.kron(Z,R)
d=len(J)
rho=np.eye(d)/d


def check(a,b):
    np.testing.assert_allclose(a,b,atol=2e-10,rtol=0,equal_nan=False)


def turn(u):
    return (expm(-K*u/2)@J@expm(K*u/2))


def one(L):
    # Heisenberg generator on the full real matrix space.
    D=np.eye(d*d)
    B=np.array([L(x.reshape(d,d)).flatten() for x in D]).T
    def back(M,x):
        return (M@x.ravel()).reshape(d,d)
    check(back(B,np.eye(d)),0)
    def loss(M):
        return 1-np.trace(J.T@back(M,J))/d
    F=np.linalg.inv(D-B/2)
    omega=back(F.T,rho)
    check(np.trace(omega),1.)
    assert np.linalg.eigvalsh(omega).min()>-1e-10
    delta=sum(abs(np.linalg.eigvalsh(omega-rho)))
    assert delta<=np.sqrt(max(0,d*np.trace(omega@omega)-1))+1.e-7
    A=loss(F@F)
    assert -1.e-10<=A<=2+1.e-10
    worst=max(loss(expm(t*B)) for t in np.linspace(0,1,19))
    assert worst<=delta+4*np.exp(2)*A+2.e-10
    if delta<1.e-10:
        assert worst<=2*A+1.e-9
    return delta


check(K@J,-J@K)
for u in np.linspace(0,30,121):
    check(np.trace(J.T@turn(u))/d,np.cos(u))
    y=(u/2)**2
    gamma=y*(3+y)/(1+y)**2
    assert 1-np.cos(min(u,np.pi))<=2*gamma+1.e-12
for stationary in [False,True]:
    for _ in range(60):
        g=rng.normal(size=(d,d))
        g=g-g.T
        jumps=[rng.normal(size=g.shape) for _ in range(3)]
        if stationary:
            jumps+=[a.T for a in jumps]
        def rule(x):
            return x@g-g@x+sum(a.T@x@a-(a.T@a@x+x@a.T@a)/2 for a in jumps)
        drift=one(rule)
        if stationary:
            check(drift,0)
print("121 rotations and 120 Markov generators with 19 inspections each passed.")
print("Two-ring ratio approaches two. Perfect aliases on a finite equally spaced clock.")
for r in [1,4,40,400]:
    w=2*np.pi*r
    y=(w/2)**2
    check(np.mean(1-np.cos(w*np.arange(1,9))),0)
    print(f"  {r:3d} turns   two-ring ratio {2*(1+y)**2/(y*(3+y)):.9f}   grid deficit 0")
print("Finite nonstationary examples. Target time 1, wait rate 2.")
print("Stages      loss at 1 >=     two-ring loss <=     reset drift >=")
for k in [100,10000,10**6,10**8,10**10,10**12]:
    r=k/(1-k**(-.25))
    a=k**.125
    p=np.exp(-a-k*np.log1p(-a/r))*gammainc(k,r-a)
    avg=4*np.exp(-k*np.log1p(2/r))*(k/(r+2)/(a+2)+1/(a+2)**2)
    weight=k*k/(k*k+k+1)
    lower=2*weight*p
    upper=2*(weight*avg+1-weight)
    drift=2*weight*r/(r+2)
    assert 0<lower<2 and 0<upper<2 and 0<drift<2
    print(f"{k:13d}  {lower:12.7f}     {upper:12.7f}       {drift:12.7f}")
print("The delay line is evaluated from its waiting law without allocating its matrix.")
