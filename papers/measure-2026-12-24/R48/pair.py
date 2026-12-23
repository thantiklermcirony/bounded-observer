"""R48. Pair reduction vs explicit state vector, phase and noise checks."""
import numpy as np
from math import comb, log, sqrt, cos
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

theta = 4*log(2)
shear = -2*(log(2)-5/8)
asym = -0.4*shear**2-1.6*shear


def nodes(n, lo=0):
    t,w=np.polynomial.legendre.leggauss(n)
    return (1+lo+(1-lo)*t)/2, (1-lo)*w/2


def H(z,x,lam):
    return np.sqrt(1+2*z+2*x*z**2+lam*z**4*(x-.5)**2/(1+z)**2)


def steps(n,lam,order=40,lo=0):
    """Rationalized F(k+1) - F(k), cancelling common divergent action."""
    z,w=nodes(order,lo)
    x=np.arange(n)[:,None]/n
    y=x+1/n
    return (4*(2+lam*(z/(1+z))**2*(x+y-1))/(H(z,x,lam)+H(z,y,lam)))@w


def binomial(n):
    p=np.ones(n+1)
    j=n//2
    p[j+1:]=np.cumprod((n-np.arange(j,n))/np.arange(j+1,n+1))
    p[:j]=np.cumprod(np.arange(j,0,-1)/np.arange(n-j+1,n+1))[::-1]
    return p/p.sum()


def read(n,lam,lo=0):
    phi=theta-4*log(1+lo)
    d=steps(n,lam,lo=lo)
    a,b=d[:-1]-phi,d[1:]-phi
    p=binomial(n-2)
    yy=p@(np.sin((a+b)/2)**2)
    yz=p@((np.sin(b)-np.sin(a))/2)
    w=1-.4*yy-1.6*yz
    single=binomial(n-1)@np.exp(1j*d)
    low=1+(n-1)*(yy-sqrt(yy**2+4*yz**2))/2
    return single, yy, yz, w, low


def direct(n,lam,lo=0):
    # Independently evaluate relative action and trace out n-2 spins.
    z,w=nodes(24,lo)
    phi=theta-4*log(1+lo)
    x=np.arange(n+1)[:,None]/n
    phase=4*n*((H(z,x,lam)-H(z,0,lam))/z**2)@w
    rows=np.array([k.bit_count() for k in range(2**n)])
    psi=np.exp(-1j*phase[rows])/sqrt(2**n)
    a=psi.reshape(4,-1)
    rho=a@a.conj().T
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,1j],[-1j,0]])
    Z=np.diag([-1,1])
    XX,YY=np.cos(phi)*X+np.sin(phi)*Y,np.cos(phi)*Y-np.sin(phi)*X
    def t(A,B):
        return np.trace(rho@np.kron(A,B))
    P=t(X+1j*Y,np.eye(2))
    g=t(XX,XX)+.6*(t(YY,YY)-t(Z,Z))-.8*(t(YY,Z)+t(Z,YY))
    return np.array([P,t(YY,YY),t(YY,Z),g]), np.linalg.eigvalsh(
        rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)).min()


def run():
    for n in range(1,25):
        assert np.allclose(binomial(n),[comb(n,k)/2**n for k in range(n+1)],rtol=1e-13,atol=1e-16)
    error=0.
    for n in range(2,13):
        for lam in (0,.25,.5,.75,1):
            for zf in (0,.25,.8):
                u,v=direct(n,lam,zf)
                error=max(error,max(abs(u-np.array(read(n,lam,zf)[:4]))))
                L=(1-lam)*(1-zf**3)
                if L:
                    assert u[1].real<=L*L/(16*n) and u[2].real<=-17*L/(324*n)
                    assert u[3].real>=1+L/(18*n)
                if lam==0: assert v < -1e-6
                if lam==1: assert abs(v)<1e-10
    assert error<1e-9
    print("165 full state comparisons, maximum absolute discrepancy < 1e-9")
    print("P(-X) for an independent clock = %.10f" % ((1-cos(theta))/2))
    print("N       P(-X)        N*Tyy       N*Tyz        W          N*(W-1)      min eig")
    for n in list(range(2,66))+[128,256,512,1024,4096,16384]:
        a,b,c,w,e=read(n,0)
        assert abs(a-np.exp(1j*theta))<=1/(4*sqrt(n))
        assert b<=1/(16*n) and c<=-17/(324*n) and w>=1+1/(18*n)
        assert .5<e<1
        assert max(abs(steps(n,1)-theta))<1e-13
        if n in [2,4,8,16,64,256,1024,4096,16384]:
            print(f"{n:5d}  {(1-a.real)/2:.10f}  {n*b:.8f}  {n*c:.8f}  {w:.9f}  {n*(w-1):.8f}  {e:.8f}")
    print("Limit shear %.10f, limit N*(W-1) %.10f" % (shear,asym))
    assert abs(n*b-shear**2)<5e-6 and abs(n*c-shear)<5e-6
    assert abs(n*(w-1)-asym)<5e-6
    print("N=64, lambda, P(-X), W, minimum transverse raw second moment")
    for lam in [0,.25,.5,.75,1]:
        a,b,c,w,e=read(64,lam)
        print(f"{lam:4.2f} {(1-a.real)/2:.9f} {w:.9f} {e:.8f}")
    for zf in [.5,.1,.01,1e-4]:
        n=64
        assert max(abs(steps(n,0)-steps(n,0,lo=zf)))<=4*zf
        print("N=64 z=%g W=%.10f" % (zf,read(n,0,zf)[3]))


if __name__=='__main__':
    run()
