"""Exact arithmetic for the background phase and positive-pulse estimate."""
from fractions import Fraction as F
from math import isqrt, sqrt, sin

if not __debug__:
    raise RuntimeError('Enable assertions')
A,C=F(80594,10**8),F(34124,10**8)
s,P,N=18,10**90,17393*10**42
width=F('1e-10')

def surd(x):
    m=10**30
    a=isqrt(m*m*x.numerator//x.denominator)
    lo,hi=F(a,m),F(a+1,m)
    assert lo*lo<=x<hi*hi
    return lo,hi

def atan_inv(j):
    a=sum(F((-1)**i,(2*i+1)*j**(2*i+1)) for i in range(16))
    return a,a+F(1,33*j**33)

def integral():
    # Composite trapezoid, smooth cells plus a single corner.
    assert A+C>F('.033')**2 and 11/F('.033')<334
    assert (4+24+F(39,2))/F('.033')<1500
    grid=65536
    scale=10**13
    total=0
    for j in range(grid,2*grid+1):
        b=min(j*j-grid**2,8*grid**2-2*j*j)
        assert 0<=b<=2*grid**2
        top=(scale*b)**2*10**8
        bottom=grid*(80594*grid**3+34124*j**3)
        low=isqrt(top//bottom)
        assert low**2*bottom<=top<(low+1)**2*bottom
        total+=low*(1 if j in (grid,2*grid) else 2)
    mid=F(total,2*grid*scale)
    slack=F(125+334,grid**2)
    return mid-slack,mid+F(1,scale)+slack

def run():
    for t in (1,3,4):
        assert min(9,3*t)-(1+2*t)==min(t-1,8-2*t)
    i,j=integral()
    assert F('20.2382804')<i<j<F('20.2382808')
    a,b=atan_inv(5)
    c,d=atan_inv(239)
    pi_lo,pi_hi=16*a-4*d,16*b-4*c
    assert F('3.14159265358')<pi_lo<pi_hi<F('3.14159265360')
    k0,k1=[v*N**2/(2*s*P) for v in surd(C)]
    assert F('.15523')<k0<k1<F('.156')
    phase0,phase1=k0*i,k1*j
    assert 0<phase0-pi_hi<phase1-pi_lo<F('2e-6')
    print('Weighted inverse expansion in [%.11f, %.11f]'%(float(i)-1e-11,float(j)+1e-11))
    print('k = %.14f, phase minus pi in [%.10g, %.10g]'%
          (float(k0),float(phase0-pi_hi)-1e-13,float(phase1-pi_lo)+1e-13))
    # Uniform upper bounds, applied to the unreduced matrix of total added energy.
    assert A>F('.028')**2 and A+8*C<F('.060')**2 and C<F('.019')**2
    h0,h1=F('.028'),F('.06')
    m=24*k1
    peak=m+pi_hi*h1/width
    assert peak<2*10**9
    u=2*peak*F('.019')*8/(P*A)
    assert u < F('1e-78')
    action=12*k1+4*pi_hi*h1
    assert action < F('2.63')
    assert m/h0<134 and 3*width/(1-3*width)<4*width
    quantum=F('2.63')/h0*(F('1e-7')+F('1e-78')/4)
    gates=(8*134+16*pi_hi)*width
    assert quantum<F('9.4e-6') and quantum+gates < F('9.6e-6')
    wrong=(F('9.6e-6')+F('1e-6'))**2
    assert wrong < F('1.13e-10')
    print('Approximation norm bound %.7g, pulse bound %.7g, tag error < 1.13e-10.'%
          (float(quantum),float(gates)))
    # k(N/2)=k(N)/4. No phase fitting for this control.
    assert N%2==0
    print('Half momentum control: ideal tag probability %.10f, error from sin^2(pi/8) < 0.000010.'%
          sin(float(phase0)/8)**2)
    assert F('9.6e-6')+F('2e-6')/8 < F('.000010')
    assert abs(sin(float(phase0)/8)**2-(2-sqrt(2))/4) < 3e-7

if __name__=='__main__':
    run()
