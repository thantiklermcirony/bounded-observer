"""Independent checks of radial.kernel. Python 3 with NumPy, SciPy and Numba."""
import sys
from math import acosh, ceil, exp, pi, sin, sinh, sqrt
import numpy as np
from scipy.linalg import expm
from scipy.special import jv, spherical_jn
sys.dont_write_bytecode=True
from radial import kernel


def measured(n,w,D,hi):
    # Run four separate unit pulses through the actual production function.
    # Rows j correspond to initial T0,T1,T2,E2 in this order.
    raw=kernel(n,w,np.array([float(D)]),np.eye(4).reshape(1,4,4),2,hi)
    assert np.isfinite(raw).all()
    assert np.count_nonzero(raw[:3,:,1])==np.count_nonzero(raw[3,:,0])==0
    return np.column_stack((raw[:3,:,0].T,raw[3,:,1]))


def rates(n,w,top):
    # Construct independently in the orthonormal basis. The finite hierarchy
    # stops at n. The spin-two sector has no j=0,1 rows.
    j=np.arange(1,top+1,dtype=float)
    common=np.sqrt(w*(n+1-j)*(n+1+j)/((2*j-1)*(2*j+1)))
    return j*common,np.sqrt(np.maximum(0,(j-2)*(j+2)))*common


def dense(n,w,D,hi):
    d,e=rates(n,w,n)
    def prop(a):
        m=np.diag(a,-1)-np.diag(a,1)
        return expm(D*m)
    z=min(n,hi)
    T=prop(d)[2:z+1,:3]
    E=prop(e[2:])[:z-1,0]
    out=np.zeros((hi-1,4))
    out[:z-1]=np.column_stack((T,E))/np.sqrt(2*np.arange(2,z+1)[:,None]+1)
    return out


def series(n,w,D,hi):
    # Chebyshev polynomial action on three temperature columns and one E.
    # A polynomial of order J can reach rows at most J+2.
    b=sqrt(w*n*(n+2))
    X=b*D
    J=ceil(X+14*(X+1)**(1/3)+32)
    s=acosh((J+1)/X)
    tail=2*exp(X*sinh(s)-(J+1)*s)/(1-exp(-s))
    assert tail<1.e-18
    m=min(n,J+2)
    d,e=rates(n,w,m)
    A=np.column_stack((d,d,d,e))/b
    def apply(v):
        u=np.zeros_like(v)
        u[1:]+=A*v[:-1]
        u[:-1]-=A*v[1:]
        return u
    coef=jv(np.arange(J+1),X)
    f=np.zeros((m+1,4))
    f[0,0]=f[1,1]=f[2,2]=f[2,3]=1.
    g=apply(f)
    out=coef[0]*f+2*coef[1]*g
    for c in coef[2:]:
        f,g=g,f+2*apply(g)
        out+=2*c*g
    a=np.zeros((hi-1,4))
    z=min(m,hi)
    a[:z-1]=out[2:z+1]/np.sqrt(2*np.arange(2,z+1)[:,None]+1)
    return a


def flat(x,hi):
    l=np.arange(2,hi+1,dtype=float)
    f=spherical_jn(l,x)
    fp=spherical_jn(l,x,derivative=True)
    fpp=-2*fp/x-(1-l*(l+1)/x**2)*f
    spin=np.sqrt((l-1)*l*(l+1)*(l+2))
    return np.column_stack((f,sqrt(3)*fp,sqrt(45)/2*(fpp+f/3),
                            sqrt(15/8)*spin*f/x**2))


def worst(a,b):
    assert a.shape==b.shape
    return np.max(np.abs(a-b),axis=0)


def check():
    print("Absolute errors in projected T0 T1 T2 E2 kernels, max over requested rows")
    degrees=(2,3,4,5,7,9,16,30,60,90,160)
    angles=(.0001,.01,.2,.9,pi/2,2.5,3.14)
    err=np.zeros(4)
    err2=np.zeros(4)
    for n in degrees:
        w=1.e-7 if n%2 else 1.
        for x in angles:
            D=x/sqrt(w)
            hi=n+3
            a=measured(n,w,D,hi)
            b=dense(n,w,D,hi)
            assert np.max(abs(a[n-1:]))==0.
            err=np.maximum(err,worst(a,b))
            if n in (2,7,60):
                err2=np.maximum(err2,worst(b,series(n,w,D,hi)))
    print("Full matrix exponential: %d cases, all four errors below 2e-11."
          %(len(degrees)*len(angles)))
    assert max(err)<2.e-11,err
    assert max(err2)<2.e-11,err2
    print("Independent polynomial versus exponential: 21 cases below 2e-11.")
    # External large-degree tests, including forward and backward recurrence
    # either side of the transition, plus the evanescent tail beyond the peak.
    w=1.e-7
    D=93.
    print("degree  highest l    z=bS     branch   error per kernel versus polynomial")
    for n,hi in ((890,750),(5300,1200),(32600,930),(32600,940),(32600,1400),
                 (70000,2300),(110000,2300)):
        z=sqrt(n*(n+2))*sin(D*sqrt(w))
        a=measured(n,w,D,hi)
        ref=series(n,w,D,hi)
        err=worst(a,ref)
        mode="up" if z>hi+25 else "down"
        print(f"{n:6d} {hi:8d} {z:10.3f} {mode:>5s}   all < 1e-12")
        assert max(err)<1.e-12,err
    # Hold b=1 exactly in the mathematical limit.
    print("Degree sequence at b=1 versus spherical Bessel functions, 2<=l<=80")
    last=None
    for n in (1000,10000,100000,1000000,10000000):
        w=1./(n*(n+2))
        err=np.zeros(4)
        for x in (.002,.7,5.,19.,45.,85.,130.):
            err=np.maximum(err,worst(measured(n,w,x,80),flat(x,80)))
        print("%8d   "%n+" ".join("%.3g"%v for v in err))
        if last is not None:
            assert np.all(err<last*.011)
        last=err
    assert max(err)<2.e-11
    print("All interior comparisons passed.")
    # The unscaled recursion gave zero at 1e-8 and nonfinite values at
    # 1e-9 for n=100, b=1. Check all four columns after rescaling.
    count=0
    for n in (2,35,100):
        for b in (.4,1.,50.):
            w=b*b/(n*(n+2))
            for z in (1.e-5,1.e-7,1.e-8,1.e-9,1.e-12,1.e-20,1.e-40):
                got=measured(n,w,z/b,n)
                ref=dense(n,w,z/b,n)
                assert max(worst(got,ref))<1.e-12
                if z<=1.e-7:
                    assert max(abs(got[0,2:]-1/sqrt(5)))<1.e-12
                count+=1
    print("Tiny-distance regression: %d cases down to bD=1e-40, all errors below 1e-12."%count)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    check()
