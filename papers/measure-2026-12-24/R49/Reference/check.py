"""Charge-sector and loaded Ramsey checks for the R49 example. NumPy + stdlib."""
from math import isqrt, log, sqrt, pi
from fractions import Fraction as F
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def size(n):
    assert n >= 10 and n%2 == 0
    m = isqrt(n)//2
    assert 6*m <= n and n <= 16*m*m and 4*m*m <= n
    return m


def grid(order):
    z,w=np.polynomial.legendre.leggauss(order)
    return (1+z)/2,w/2


Q=grid(40)
Q2=grid(28)


def rate2(n,m,j,eta,z):
    """Explicit sum of sample and every three-particle slot."""
    k=n//2+j
    def f(a,b):
        d=z*(a+b)/n
        q=z*(b-a)/(2*n)
        return 2*d+(d+q)**2+eta*q*q
    return 1+f(n-k,k)+(m+j)*f(2,1)+(m-j)*f(1,2)


def central(n,m,eta,u=.25,mode='slots'):
    # Stable second difference by rationalizing the product h+ h-.
    z,w=Q
    z,w=u+(1-u)*z,(1-u)*w
    c=1+eta
    beta=1-3/n
    h02=(1+z)**2+12*m*z/n+(37+eta)*m*z*z/(2*n*n)
    if mode=='one':
        beta=1-6*m/n
        h02=(1+z)**2+12*m*z/n+36*(m*z/n)**2
        c*=2
    v=m/n
    hp=np.sqrt(h02+2*beta*z*z*v+c*(z*v)**2)
    hm=np.sqrt(h02-2*beta*z*z*v+c*(z*v)**2)
    M=c*h02-(beta*z)**2
    denom=(hp*hm+h02-c*(z*v)**2)*(hp+hm+2*np.sqrt(h02))
    return 32*n*v*v*((M/denom)@w)


def limit(eta,u):
    return 4/(1+u)-1/(1+u)**2-7/4+2*eta*log(2/(1+u))


def gate(chi):
    return np.array([[1,np.exp(1j*chi)],[np.exp(-1j*chi),-1]])/sqrt(2)


def direct(n,m,eta,u):
    # Explicit sum of densities evaluated with an independent quadrature.
    z,w=Q2
    z,w=u+(1-u)*z,(1-u)*w
    product=1.
    for j in (-m,m):
        hx=np.sqrt(rate2(n,m,j,eta,z))
        h0=np.sqrt(rate2(n,m,0,eta,z))
        phase=4*n*(((hx-h0)/z**2)@w)
        psi=gate(0)[:,0]*np.exp(-1j*np.array([0,phase]))
        outcomes=[2*abs((gate(chi)@psi)[0])**2-1 for chi in (0,pi/2)]
        product*=complex(*outcomes)
    return product


def test_slots():
    count=0
    for n in (10,16,36,64,256):
        m=size(n)
        for j in range(-m,m+1):
            # Slot population list. Each move exchanges exactly one 0 and one 1.
            b=[n//2+j]+[1]*(m+j)+[2]*(m-j)
            a=[n-b[0]]+[3-x for x in b[1:]]
            assert sum(a)==sum(b)==n//2+3*m and min(a+b)>0
            if j>-m:
                assert sum(abs(x-y) for x,y in zip(b,previous))==2
            previous=b
            for z in (F(1,5),F(1,2),F(1)):
                for eta in (F(0),F(1,3),F(1),F(2)):
                    v=F(j,n)
                    h02=(1+z)**2+12*m*z/n+(37+eta)*m*z*z/(2*n*n)
                    r=h02+2*z*z*(1-F(3,n))*v+(1+eta)*z*z*v*v
                    assert rate2(n,m,j,eta,z)==r
                    assert 0 <= r-(1+z)**2 <= F(17*m,n)*z
                    assert r <= (1+2*z)**2
                    count+=1
    print(count,"exact charge and energy checks passed.")


def check_ramsey():
    count=0
    for n in (10,16,36,64,256,1024):
        m=size(n)
        for u in (0,.01,.25,.75,.95):
            last=0
            for eta in np.linspace(0,2,17):
                d=central(n,m,eta,u)
                assert 0<d<pi
                if eta<=1: assert d<pi/2
                assert abs(direct(n,m,eta,u)-np.exp(1j*d))<1e-8
                if eta>0: assert 8*(d-last) >= m*m*(1-u)/n-1e-10
                last=d
                count+=1
    print(count,"four-setting Ramsey products, errors below 1e-8.")
    print("z_f=.25. 'one' merges the slots into one distinct reference fluid.")
    print("N           m     delta(eta=0) delta(eta=1)   s_N(1)     delta(1,one)")
    for n in (10,16,64,1024,65536,10**8,10**12):
        m=size(n)
        d0,d=central(n,m,0),central(n,m,1)
        print("%13d %6d  %.9f  %.9f  %.9f  %.9f"%
              (n,m,d0,d,d*n/(2*m*m),central(n,m,1,mode='one')))
    target=limit(1,.25)
    print("s(1) %.9f, limiting delta(1) %.9f."%(target,target/2))
    assert abs(d*n/(2*m*m)-target)<1e-4
    assert abs(central(n,m,1,mode='one')*n/(2*m*m)-target-4*log(2/1.25))<1e-4
    for coeff in (1,2):
        print("z_f=.5 eta_eff=%d: delta(N=64) %.9f, limiting delta %.9f."%
              (coeff,central(64,4,coeff,.5),limit(coeff,.5)/2))
    # Recompute both aggregate densities before evaluating the nonlinear term.
    n=256
    m=size(n)
    z=F(1,2)
    for j in (-m,0,m):
        one=n//2+j+(m+j)+2*(m-j)
        zero=n//2-j+2*(m+j)+(m-j)
        Z=z*(one+zero)/n
        Q=z*(one-zero)/(2*n)
        h2=1+2*Z+(Z+Q)**2+Q**2
        assert Q==0 and h2==(1+z*(1+F(6*m,n)))**2


def test_drive():
    # Isolated pointwise root and perturbation inequalities on the active block.
    I=np.eye(2)
    count=0
    for n in (16,256,4096,65536):
        m=size(n)
        width=n**(-.75)
        for j in (-m,m):
            for eta in (0,.5,1,2):
                for z in (.25,.5,.95,1.):
                    d=np.diag([rate2(n,m,r,eta,z) for r in (0,j)])
                    for chi in (0,pi/2):
                        J=gate(chi)
                        p=(I-J)/2
                        assert np.linalg.norm(p@p-p)<1e-12
                        drive=pi*(1+z)*p/width
                        val,Q0=np.linalg.eigh(d+z*drive/(6*n))
                        exact=(12*n/z)*(Q0*np.sqrt(val))@Q0.conj().T
                        ideal=(12*n/z)*(1+z)*I+drive/(1+z)
                        assert np.linalg.norm(exact-ideal,2)<=102*m+pi**2/(24*n*width**2)
                        count+=1
    n=10**24
    m=size(n)
    width=n**(-.75)
    err=408*m*width+pi**2/(12*n*width)
    assert err<.000205 and 8*sqrt(2)*err<.75/(2*pi)
    print(count,'driven root inequalities. This is a pointwise check.')
    print("N=1e24: per-run state error bound %.10f. Product error below %.8f."%
          (err,4*sqrt(2)*err))


if __name__=='__main__':
    test_slots()
    check_ramsey()
    test_drive()
