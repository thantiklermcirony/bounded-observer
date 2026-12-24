"""Sharp transfer amplitudes, h=1,2,3. Only the Python standard library."""
from math import cos,sin,pi,sqrt,comb,factorial
from cmath import exp
from fractions import Fraction as Q

def root(A):
    lo=0.
    hi=min(A,pi/2)
    for j in range(64):
        t=(lo+hi)/2
        if (A+t)*cos(t)>sin(t)+sin(A):
            lo=t
        else:
            hi=t
    return (lo+hi)/2

def solution(h,A):
    """For 0<A<h*pi/2, return E, polynomial, spectral data and path edges."""
    if h==1:
        return sin(A),lambda x:cos(A),[(-A,.5),(A,.5)],[A]
    if h==2:
        b=sin(A)/A
        return sin(A/2)**2,lambda x:(1+cos(A))/2-1j*b*x,[
            (-A,.25),(0,.5),(A,.25)],[A/sqrt(2)]*2
    t=root(A)
    b=cos(t)
    m=(b-cos(A))/(A*A-t*t)
    assert 0<t<min(A,pi/2) and A-t<pi
    assert 0<b<2*m<sin(t)/t
    assert abs((A+t)*b-sin(A)-sin(t))<2e-14
    w=2*(A+t)
    return sin(t)-b*t,lambda x:b-m*(x*x-t*t)-1j*b*x,[
        (-A,t/w),(-t,A/w),(t,A/w),(A,t/w)],[sqrt(A*t),A-t,sqrt(A*t)]

def apply(edges,v):
    return [(edges[i-1]*v[i-1] if i else 0)+(edges[i]*v[i+1] if i<len(edges) else 0)
            for i in range(len(v))]

def check(h,A):
    e,p,atoms,edges=solution(h,A)
    assert abs(sum(w for x,w in atoms)-1)<1e-14
    assert all(abs(abs(exp(-1j*x)-p(x))-e)<1e-13 for x,w in atoms)
    for j in range(h):
        assert abs(sum(w*(exp(-1j*x)-p(x))*x**j for x,w in atoms))<1e-13
    # Grid is diagnostic. The note proves the continuous envelope.
    for i in range(1025):
        x=A*i/1024
        assert abs(exp(-1j*x)-p(x))<=e+3e-14
    # Check nearest-neighbour realization without diagonalizing it.
    v=[1+0j]+[0j]*h
    acc=0j;factor=1+0j
    for j in range(70):
        if j<h:assert v[-1]==0
        acc+=factor*v[-1]
        if j<2*h+2:
            spectral=sum(w*x**j for x,w in atoms)
            assert abs(v[0]-spectral)<1e-11*(1+abs(spectral))
        v=apply(edges,v)
        factor*=-1j/(j+1)
    assert abs(abs(acc)-e)<1e-13
    return e

if __name__=="__main__":
    for h in (1,2,3):
        for i in range(1,200):
            check(h,h*pi*i/400)
    print("PASS 597 designs, 1025 nonnegative grid points each, extremal atoms and target moments")
    print("PASS tridiagonal paths, spectral moments and independent exponential series")
    for h in (1,2,3):
        for j in (1,2,3):
            A=h*pi*j/8
            e=check(h,A)
            print(f'h={h} B/(h*pi)={j/4:.2f} amplitude={e:.9f} probability={e*e:.9f}')
    t=root(pi)
    e=check(3,pi)
    old=sin(pi/3)**3
    assert e>old
    print(f'h=3 B=2*pi  t={t:.9f} optimum={e:.9f} vs equal-spacing={old:.9f}')
    print(f'probability {e*e:.9f} vs {old*old:.9f}')
    # Equal spacing gives an exact endpoint transfer. Units are pi.
    for h in range(1,22):
        for j in range(h):
            for origin in [Q(0),Q(-13,4),Q(19,5)]:
                assert sum((-1)**i*comb(h,i)*(origin+i)**j for i in range(h+1))==0
    print("PASS exact translated binomial witnesses through h=21")
    for h in (1,2,3):
        A=.1
        e=check(h,A)
        lead=A**h/(2**(h-1)*factorial(h))
        R=A**(h+2)/factorial(h+2)
        J=A**(h+1)/factorial(h+1)
        assert lead-R<=e<=sqrt((lead+R)**2+(J+R)**2)
    print("PASS small-time envelopes for h=1,2,3")
