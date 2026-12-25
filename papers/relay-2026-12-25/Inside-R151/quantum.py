"""Independent finite checks for the one-particle moving-contact calculation."""
from math import pi, log, cos, sin, sqrt, fsum
from fractions import Fraction as F


def kinematics(K,eps,M,j,L):
    assert j>0>L and M>0 and eps>0
    a,b = j-K/M,K/M-L
    alpha,beta = sqrt(a*a+2*eps/M),sqrt(b*b+2*eps/M)
    p,q = M*(alpha-a),-M*(beta-b)
    return a,b,alpha,beta,p,q


def boundary(K,eps,M,j,L):
    a,b,A,B,_,_ = kinematics(K,eps,M,j,L)
    # Use (r-c)/(r+c) = 2 eps / [M (r+c)^2].
    re = fsum(log(2*eps/(M*(r+c)**2))/r for c,r in ((a,A),(b,B)))/(2*pi)
    return re, .5*(1/A+1/B)


def elements(K,eps,M,j,L,g):
    _,_,A,B,_,_ = kinematics(K,eps,M,j,L)
    re,im = boundary(K,eps,M,j,L)
    t = 1/(1/g-re+1j*im)
    return 1-1j*t/A, -1j*t/sqrt(A*B), 1-1j*t/B


def simpson(f,n):
    return fsum((1 if k in (0,n) else 4 if k%2 else 2)*f(k/n)
                for k in range(n+1))/(3*n)


def principal(c,eps,M):
    # Cancel the simple pole symmetrically on [0,2x], then map [2x,infinity)
    # by t=2x/u. Integrate the remaining real terms numerically.
    r = sqrt(c*c+2*eps/M)
    x,d = M*(r-c),M*(r+c)
    return simpson(lambda u: 2*x/(r*(2*x*u+d))-4*M/((2-u)*(2*x+d*u)),16384)


def checks():
    count = 0
    for M in (1,6):
        for j,L in [(1,-1),(2,-1),(3,-2)]:
            for V in (L-1,L,(j+L)/2,j,j+1):
                K=M*V
                for eps in (.5,2.,8.):
                    a,b,A,B,p,q=kinematics(K,eps,M,j,L)
                    Q=p-q
                    assert p>0>q
                    assert abs((j-L)*p - (((K-p)/M-L)*Q+Q**2/(2*M)))<1e-10
                    assert abs((K-q)**2/(2*M)+L*q-(K-p)**2/(2*M)-j*p)<1e-10
                    # Differentiate root momenta at fixed K numerically.
                    h=1.e-5
                    vals=[kinematics(K,eps+r*h,M,j,L) for r in (1,-1)]
                    dp,dq=[(vals[0][i]-vals[1][i])/(2*h) for i in (4,5)]
                    assert abs(dp*A-1)<2e-8 and abs(dq*B+1)<2e-8
                    re,_=boundary(K,eps,M,j,L)
                    other=(principal(a,eps,M)+principal(b,eps,M))/(2*pi)
                    assert abs(re-other)<2e-8
                    for g in (-3.,.1,1.,7.):
                        x,r,y=elements(K,eps,M,j,L,g)
                        assert abs(abs(x)**2+abs(r)**2-1)<1e-12
                        assert abs(abs(y)**2+abs(r)**2-1)<1e-12
                        assert abs(x.conjugate()*r+r.conjugate()*y)<1e-12
                        assert abs(r)**2<=4*A*B/(A+B)**2+1e-12
                    count+=1
    print(count,'recoil, Jacobian and principal value tests passed.')
    print(4*count,'matrix unitarity and reflection bound tests passed.')


def shapes():
    # E in [d,2d], K in [-d,d]. Sine windows extended by zero, H^1.
    d=.125
    for j in (2,-1):
        def terms(n=40):
            for a in range(n):
                u=pi*(a+.5)/n
                for b in range(n):
                    v=pi*(b+.5)/n
                    yield 4*(sin(u)*sin(v))**2/n**2, (
                        pi*(cos(u)*sin(v)+2*j*sin(u)*cos(v))/(n*d))**2
        mass,w2=map(fsum,zip(*terms()))
        assert abs(mass-1)<1e-12
        assert abs(w2-(pi/d)**2*(.25+j*j))<1e-9
        print('Wave RMS around ray | slope',j,'| d=1/8 | %.6f'%sqrt(w2))


def minimax():
    # X=C-L, Y=R-L, w=V-L. Exact rational two-arm optimization checks.
    count = 0
    for X in map(F, range(1,7)):
        for Y in map(F, range(int(X)+1,11)):
            w = X*Y/(X+Y)
            loss = ((Y-X)/(Y+X))**2
            assert (1-2*w/X)**2 == loss == (1-2*w/Y)**2
            for i in range(1,80):
                z = X*i/80
                assert max((1-2*z/X)**2,(1-2*z/Y)**2)>=loss
                count += 1
    print(count, 'exact two-route checks plus 39 equal-loss velocities passed.')


def examples():
    M,j,L=6,2,-1
    K=M*(j+L)/2
    g=1/boundary(K,1.,M,j,L)[0]
    x,r,_=elements(K,1.,M,j,L,g)
    assert abs(x)<1e-12 and abs(r+1)<1e-12
    print('Tuned single point | M=6 j=2 L=-1 K=3 excess=1 | g=%.6f reflection=1'%g)
    print('Fixed contact g=1 | M=6 j=2 L=-1 K=0')
    print('excess       reflect     reflect * log(excess)^2')
    for n in (1,3,6,12,24,48):
        eps=10.**(-n)
        R=abs(elements(0.,eps,M,j,L,1.)[1])**2
        print('1e-%-2d      %.8f     %.6f'%(n,R,R*log(eps)**2))
    print('Limiting scaled value %.6f'%(4*pi*pi*j*(-L)/(j-L)**2))
    print('PASS')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    checks()
    shapes()
    minimax()
    examples()
