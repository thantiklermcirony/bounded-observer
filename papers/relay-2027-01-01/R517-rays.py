"""Examples for R517-rays.md. NumPy. No hardware data."""
from math import sqrt, cos, sin, pi
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions.")
norm=np.linalg.norm
rng=np.random.default_rng(5717)

# Coordinates (a,v) stand for (a e + v)/k. The mass is a.
def record(v):
    return np.r_[1.,v]

def run(n,free):
    eps=10.**rng.uniform(-5,-2.5)
    k=2. if free else 2+eps**2
    o=record(np.zeros(n))
    e=k*o
    def G(X,Y):
        return np.dot(X,Y)/k
    def J(X,Y):
        return np.r_[np.dot(X,Y),X[0]*Y[1:]+Y[0]*X[1:]]/k
    def dist(X):
        return norm(X)/sqrt(k)
    # Cone section v_last >= slope*|v|, within the unit ball.
    slope=eps/3
    def physical(X):
        return (abs(X[0]-1)<1.e-10 and norm(X[1:])<=1+1.e-10 and
                X[-1]>=slope*norm(X[1:])-1.e-10)
    def endpoint(X):
        return record(X[1:]/norm(X[1:]))
    def plus(X):
        Y=X+J(X,X)
        return Y/Y[0]
    a=2*pi/3+rng.uniform(-eps,eps)
    L=np.eye(n)
    L[:2,:2]=[[cos(a),-sin(a)],[sin(a),cos(a)]]
    noise=eps**2
    b=np.zeros(n)
    b[-1]=noise
    L*=(1-noise)
    def T(X):
        return np.r_[X[0],L@X[1:]+X[0]*b]
    v=rng.normal(size=n)*eps/np.sqrt(n)
    v[0]=1.
    v[-1]=2*eps
    x=record((1-noise)*v/norm(v))
    y=T(x)
    z=T(y)
    w=T(z)
    P=G(J(x,y),z)
    h=sqrt(1+8*P)
    assert h<=1/16 and all(physical(X) for X in (o,x,y,z,w))
    vectors=[k*X-e for X in (x,y,z)]
    residuals=[J(e,e)-e]+[J(e,u)-u for u in vectors]
    residuals.extend(J(u,v)-G(u,v)*o for i,u in enumerate(vectors) for v in vectors[i:])
    assert len(residuals)==10 and max(G(a,a) for a in residuals)<1.e-27
    c=(x+y+z)/3
    d=(x-y)/sqrt(3)
    dp=(y-z)/sqrt(3)
    m=2*T(c)-T(o)
    u=2*c-o
    assert abs(norm(c[1:]))<=h/3
    assert dist(dp)**2>=(1-h)/k
    assert dist(T(c)-T(o))<=2*h/3
    for X in (c,c+d/2,c-d/2,c+dp/2,c-dp/2):
        a=endpoint(X)
        rho=norm(X[1:])
        assert physical(a) and physical(X) and physical(T(a))
        assert norm(plus(X)[1:]-X[1:]*(k+2)/(k+1+rho**2))<1.e-12
        assert norm(X-((1-rho)*o+rho*a))<1.e-12
        if X is not c:
            assert abs(rho-.5)<=3*h/4
    for sign in (1,-1):
        assert dist(m+sign*dp-T(endpoint(c+sign*d/2)))<=3*h
        assert dist(u-sign*dp-endpoint(c-sign*dp/2))<=3*h
        assert G(m+sign*dp,u-sign*dp)>=-6*h-9*h*h
    assert dist(m-u)**2<=22*h
    assert dist(w-x)<=15*sqrt(h)
    if free:
        assert norm(T(c)[1:]-c[1:])<=3*sqrt(h)
    # Each sector is stable under the plus and minus branches.
    # In these coordinates the vector parts are nonnegative multiples of the sum.
    for A,B in ((x,y),(y,z),(z,x)):
        for sign in (1,-1):
            out=(A+B)/2+sign*J(A,B)
            assert out[0]>0 and physical(out/out[0])

for n in (3,4,8,16):
    for free in (False,True):
        for _ in range(50):
            run(n,free)
print("400 restricted vector-ball cases passed in dimensions 3, 4, 8 and 16.")
print("Ten residual checks, radial returns, step bounds and both signs checked.")
