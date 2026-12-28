"""R310. Exact rational weights and independent finite checks. NumPy + standard library."""
from fractions import Fraction as Q
from math import cos,pi,sin,log,ceil
import numpy as np


def weights(m):
    assert m>=2
    seq=list(range(1,m))+list(range(m,0,-1))
    # Values fit int64 for all m used here.
    assert 2*m**3 < 2**63-1
    c=np.convolve(np.array(seq,dtype=np.int64),seq)[2*m-2:].tolist()+[0,0]
    v=[Q(c[k-1]-c[k+1],k) for k in range(1,2*m)]
    z=2*sum(v[::2])
    w=[1-sum(v)/z]+[x/z for x in v]
    assert all(x>=0 for x in w) and sum(w)==1
    assert sum((-1)**j*x for j,x in enumerate(w))==0
    return w,z


def mean(w,x):
    return sum(float(q)*cos(k*x) for k,q in enumerate(w))


def invert(w,q):
    if q<=0:return pi
    if q>=1:return 0.
    lo,hi=0.,pi
    for _ in range(55):
        mid=(lo+hi)/2
        if mean(w,mid)>q:lo=mid
        else:hi=mid
    return (lo+hi)/2


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print("Exact M=2 weights",*[str(v) for v in weights(2)[0]])
    for m in range(2,35):
        w,z=weights(m)
        for x in np.linspace(.01,pi-.01,35):
            derivative=sum(float(q)*k*sin(k*x) for k,q in enumerate(w))
            direct=sin(x)*abs(sum(np.exp(1j*x*k) for k in range(m)))**4/float(z)
            assert abs(derivative-direct)<1e-10
        f=[mean(w,x) for x in np.linspace(0,pi,203)]
        assert max(np.diff(f))<=1e-12
    print("33 exact weight laws, 1155 derivative comparisons, 6666 adjacent values.")
    print("M    wait response for rates 0, 0.5, 1, 2, 4 at Mh=1")
    for m in (4,8,16,32,64,128,256,512,1024):
        w,z=weights(m)
        values=[mean(w,2*r/m) for r in (0,.5,1,2,4)]
        print(f"{m:4d}",*(f"{x:.7f}" for x in values))
        assert all(abs(m*invert(w,p)/2-r)<1e-8 for p,r in zip(values[1:],(.5,1,2,4)))
    m=64
    w,z=weights(m)
    k=64
    rates=[.8,pi-.8]
    straight=[cos(2*k*r/m) for r in rates]
    assert abs(straight[0]-straight[1])<1e-12
    q=[mean(w,2*r/m) for r in rates]
    gap=q[0]-q[1]
    assert gap>0
    n=ceil(8*log(100)/gap**2)
    print('One chosen wait, same correlation %.8f and %.8f'%tuple(straight))
    print('Weighted wait, different means %.8f and %.8f'%tuple(q))
    print('Sufficient independent trials, one-sided error <=1% for either rate:',n)
    print('Longest trial',2*m,'flights. Mean flights counting k=0 as one setup flight %.6f'%
          sum(float(v)*(k+1) for k,v in enumerate(w)))
    # Independent evaluation of the finite integral by Gauss-Legendre quadrature.
    nodes,coef=np.polynomial.legendre.leggauss(180)
    for x in (0,1/m,3/m,pi/2,2.6):
        y=(nodes+1)*(pi-x)/2+x
        val=(pi-x)/2*np.dot(coef,np.sin(y)*(np.sin(m*y/2)/np.sin(y/2))**4)/float(z)
        assert abs(val-mean(w,x))<3e-11
    print('All finite integral checks passed.')


if __name__=='__main__':
    main()
