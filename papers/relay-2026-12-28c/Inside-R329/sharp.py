"""Specialized 001 half-tick envelope. NumPy only. No observations."""
from math import pi, sqrt, log, expm1
import numpy as np
from stable import fourier, coef, certify

a=fourier(3)
b=8+4*(a[1]+4*a[2])
m=4/3-2*(a[1]+4*a[2])-32*a[2]+4*b
C=2/b
assert m+4*b/9>0 and 0.50599<C<.50601
assert np.isclose(a[2],(8*pi/(3*sqrt(3))-a[0])/3)
print("Half-step error cost: b, m, C",*(f"{x:.8f}" for x in [b,m,C]))
z=np.linspace(-8*pi,8*pi,100001)
y=1-np.cos(z/2)
g=z**2-np.cos(np.outer(z,np.arange(3)))@a
r=abs(np.exp(-1j*z/2)-np.exp(-1j*np.outer(z,np.arange(3)))@coef(3,.5))**2
assert max(abs(r-2/9*y*(1-2*y)**2*(9-4*y)))<1e-11
assert min(g-y*(1-2*y)**2*(b+m*y))>-1e-11
assert min(C*g-r)>-1e-11
print("100001 frequencies, factorization and lower bounds passed.")
def limit(e,v=.001):
    G=v+2*sqrt(e)*sum(abs(a[1:]))
    E=sqrt(C*G)+5*sqrt(e)/3
    return max(0.,1/3-E)**2,min(1.,1/3+E)**2
print("001, assumed variance excess .001. Error cap, general interval, special interval")
for e in (0.,1e-8,1e-6,1e-5,1e-4,1e-3):
    _,l,h=certify('001',[e]*3,a[0]+.001,.5,'1')
    u,v=limit(e)
    assert l<=u<=1/9<=v<=h+1e-10
    print(e,*(f"{q:.6f}" for q in [l,h,u,v]))
rng=np.random.default_rng(32902)
for d in range(3,13):
    for _ in range(150):
        X=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        U=np.linalg.qr(X)[0]
        z=rng.normal(size=d)*10**rng.uniform(-3,2)
        mu,v=rng.uniform(),rng.uniform()
        spectrum=np.array([1-mu,mu*(1-v),mu*v]+[0.]*(d-3))
        R=abs(np.exp(-1j*z/2)-np.exp(-1j*np.outer(z,np.arange(3)))@coef(3,.5))**2
        G=z**2-np.cos(np.outer(z,np.arange(3)))@a
        w=abs(U)**2@spectrum
        assert w@R<=C*(w@G)+1e-10
print("1500 random mixtures passed the residual check.")
for n in (5000,50000):
    e=-expm1(log(.03/3)/n)
    u,v=limit(e)
    nh=int(np.ceil(log(.01)/log(v)))
    assert v**nh<=.01<v**(nh-1)
    print("Design only. Zero misses in %d trials per integer, e <= %.9f, upper %.6f, %d on in a row (fixed count)."% (n,e,v,nh))
# A fixed alternative q=.45 with exact integer labels. Every count is set in advance.
from math import comb, sin
def tail(n,k,q):
    return sum(comb(n,i)*q**i*(1-q)**(n-i) for i in range(k,n+1))
u=.3053 # rounded upwards from 50000/label plan
assert v<u
q=.45
n=300
k=next(k for k in range(n+1) if tail(n,k,u)<=.01)
print("Fixed design. Additional %d half ticks. Reject at >=%d on."%(n,k))
print("Binomial tails under cap and alternative %.8f %.8f"%(tail(n,k,u),tail(n,k,q)))
print("Alternative spectator weight on raised middle %.8f"%((q-1/9)/(1-1/9)))
V=a[0]+.001
pmax=sin(sqrt(V)/2)**2
print("Two-time speed bound at exact initial off %.8f"%pmax)
assert q<pmax
