"""Sharp convex clock and positive-curvature controls. Python 3.12, NumPy."""
from math import log, sqrt, comb
import numpy as np

if not __debug__:
    raise RuntimeError('Enable assertions')


def grid(u,order=36):
    v,w=np.polynomial.legendre.leggauss(order)
    return (1+u+(1-u)*v)/2, w*(1-u)/2


def binom(n):
    w=np.ones(n+1)
    mid=n//2
    w[:mid]=np.cumprod(np.arange(mid,0,-1)/np.arange(n-mid+1,n+1))[::-1]
    w[mid+1:]=np.cumprod(np.arange(n-mid,0,-1)/np.arange(mid+1,n+1))
    return w/w.sum()


def read(n,u,c=1):
    # f = 2z + (z+q)^2 + (c-1)q^2, q=z*(x-1/2)
    z,w=grid(u)
    d=np.arange(n+1)[:,None]/n-.5
    h=np.sqrt(1+2*z+z*z*(1+2*d+c*d*d))
    delta=(4*(2+c*(d[:-1]+d[1:]))/(h[1:]+h[:-1]))@w
    theta=4*log(2/(1+u))
    a,b=delta[:-1]-theta,delta[1:]-theta
    p=binom(n-2)
    yy=p@np.sin((a+b)/2)**2
    yz=p@(np.sin(b)-np.sin(a))/2
    mu=binom(n-1)@np.cos(delta-theta)
    return mu,yy,yz,delta


def independent(n,u):
    # Relative action from h itself. Explicit symmetric two-spin density matrix.
    z,w=grid(u,24)
    x=np.arange(n+1)[:,None]/n
    h=np.sqrt(1+2*z+z*z*(x+.5)**2)
    phase=4*n*((h-h[0])/z**2)@w-4*log(2/(1+u))*np.arange(n+1)
    amp=np.exp(-1j*phase)
    rows=np.stack((amp[:-2],amp[1:-1],amp[1:-1],amp[2:]))/2
    p=np.array([comb(n-2,k)/2**(n-2) for k in range(n-1)])
    rho=(rows*p)@rows.conj().T
    X=np.array([[0.,1.],[1.,0.]])
    Y=np.array([[0.,1j],[-1j,0.]])
    Z=np.diag([-1.,1.])
    return [np.trace(rho@np.kron(A,B)).real for A,B in [(X,np.eye(2)),(Y,Y),(Y,Z)]]


def shear(u):
    return -1.75+4/(1+u)-1/(1+u)**2


def test_hessian():
    # Along p=q-zd=0 vary d. Independent Hessian and endpoint formulae.
    count=0
    for d in np.linspace(-.49,.49,11):
        for c in [1.,1.25,2.,3.]:
            for u in [0.,.125,.5,.95]:
                z,w=grid(u)
                a=1+2*d+c*d*d
                b=2*(1+c*d)
                h=np.sqrt(1+2*z+z*z*a)
                p=2+2*z*a
                omega=z*b
                direct=(2*c/h-omega**2/(2*h**3))@w
                def edge(v):
                    return (v*b)**2/(sqrt(1+2*v+v*v*a)*(2+2*v*a))
                r=omega/p
                rest=(2*c-2*b*r+2*a*r*r)/h
                assert min(rest)>=0
                assert abs(direct-(edge(1)-edge(u)+rest@w))<1e-13
                if d==0 and c==1: assert abs(direct-shear(u))<1e-13
                count+=1
    print(count,"ray and boundary checks")


def run():
    test_hessian()
    count=0
    err=0.
    print("N     final z   alignment       N*Tyy          N*Tyz       (N-1)*Tyz")
    for u in [0.,.25,.5,.75,.95]:
        for n in [2,3,4,5,8,16,32,64,128,256,512,2048,8192]:
            mu,yy,yz,delta=read(n,u)
            D=4*(sqrt(3)-sqrt(1+2*u))
            assert min(np.diff(delta))>0 and yz>=D/(8*n)
            assert 1+1.6*yz-.4*yy>=1+2*D/(25*n)
            assert 1+(n-1)*(yy-4*yz)/5<=1-D/50
            if n<=128:
                err=max(err,max(abs(independent(n,u)-np.array([mu,yy,yz]))))
            if n in [2,16,64,256,8192]:
                print(f"{n:5}   {u:.2f}   {mu:.10f}   {n*yy:.10f}   {n*yz:.10f}   {(n-1)*yz:.10f}")
            count+=1
        assert abs(n*yz-shear(u))<.001
        assert abs(n*yy-shear(u)**2)<.002
    assert err<2e-9
    print(count,"finite convex settings, direct trace differences below 2e-9 for N <=128")
    lo,hi=1,50
    for _ in range(60):
        c=(lo+hi)/2
        delta=read(2,.5,c)[3]
        if delta[1]-delta[0]<2*np.pi: lo=c
        else: hi=c
    assert abs(delta[1]-delta[0]-2*np.pi)<1e-12
    print("Wrapped example N=2 at half density, eta = %.10f" % c)
    print("N=64, density left 1/2. Variants of the convex material")
    for c in [1.,1.125,1.25,1.5,2.]:
        mu,yy,yz,d=read(64,.5,c)
        print(f"c = {c:5.3f}   (N-1)Tyz = {63*yz:.10f}")


if __name__=="__main__":
    run()
