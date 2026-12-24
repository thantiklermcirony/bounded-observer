"""Uniform finite clock. Exact enclosures precede optional floating checks."""
from load import R,comb,isqrt,pi0,pi1,delta,P0,sy
t=sy.Symbol('t')
h=10*t**3-15*t**4+6*t**5
def moment(n):
    return 2*sum(R(int(c),i+1) for i,c in enumerate(reversed(sy.Poly(h**n,t).all_coeffs())))
d=10**26
v=isqrt(2*d*d)
def bounds(duration,weight):
    a=delta*sum(R(comb(2*n,n),4**n)*R(1,512)**n*(duration+weight*moment(n)) for n in (1,3,5))
    lo=R(v,d)*a
    hi=R(v+1,d)*(a+delta*(duration+2*weight)*R(1,512)**7*R(512,511))
    return lo,hi
B0,B1=bounds(1,0)
r0,r1=bounds(0,1)
g0,g1=bounds(21,1)
print('Plateau slope, ramp, ending slope (rounded)',*[f'{float(a):.9f}' for a in (B0,r0,g0)])
L=R('31859.47796')
H=R('31859.47799')
assert 1448<r0<r1<1449 and L<g0<g1<H
alpha=R(3,2)*R(delta,P0)/R('1.99')
assert 2-R(delta,P0)-R(1,256)>R('1.99')
assert alpha*H/(1-alpha)<R('.025')
write_err=R(72,10**14)
assert 1-R('.0125')**2/2-write_err>R('.99992')
assert 10141*pi1<L and 2*r1<L
assert 1/R(3)-2/pi1**2+R(4,10142)<R(14,100)
tail=R(200)/(10142*pi0)**3
assert tail<R(1,10**10)
error=R('.0125')*R(14,100)+write_err+tail
assert error<R('.001751')
for n in (10142,10143,10144):
    lo=n*pi0-H
    hi=n*pi1-L
    print(n,'residual distance (rounded)',float(lo))
    if n==10144:
        m=pi1**2/lo/(lo**2-pi1**2)+error
        assert m<R('.019')
        print('All larger dimensions included. Uniform probability upper bound %.8f'%(float(1+m)/2))
    elif n==10142:
        x0=pi0-hi
        x1=pi1-lo
        assert 0<x0<x1<1
        m=pi0**2*(x0-x1**3/6)/hi/(pi1**2-lo**2)-error
        assert m>R('.6')
        print('Endpoint probability lower bound %.8f'%(float(1+m)/2))
    else:
        x0=2*pi0-hi
        x1=2*pi1-lo
        assert 0<x0<x1<1
        m=pi0**2*(x0-x1**3/6)/hi/(hi**2-pi0**2)-error
        assert m>R('.04')
        print('Endpoint probability lower bound %.8f'%(float(1+m)/2))
assert R(1,256)/R('1.99')<R(1,500)
ratio=R(1,500)
assert moment(1)==1
mismatch=2*delta*(R(5,16)*ratio**3*(1-moment(3))+ratio**5/(1-ratio**2))
assert mismatch<R('.006')
print('Bound on ramp residue in radians %.8f'%float(mismatch))
print('Minimum uniform dimension 10144 for p <= 0.51 throughout [4,25]')

import numpy as np
from numpy.polynomial.legendre import leggauss
def sample(N,A):
    x=(2*np.arange(N)+1)/N-1
    weights=np.cos(np.pi*x/2)**2
    weights/=weights.sum()
    v,w=leggauss(14)
    t=(v+1)/2
    z=(10*t**3-15*t**4+6*t**5)/256
    def F(z):
        y=x*delta/P0
        return 2*x*delta*(1/(np.sqrt(2+z+y)+np.sqrt(2+z))-1/(np.sqrt(2-z+y)+np.sqrt(2-z)))
    a=sum(b*F(p) for p,b in zip(z,w))+(A-4)*F(1/256)
    g=float(r0)+float(B0)*(A-4)
    assert np.max(abs(a+g*x))<.0125
    return (1+abs(weights@np.exp(1j*a)))/2
for N in [256,4096,10141,10142,10143,10144,16384]:
    vals=[sample(N,a) for a in [4,14,25]]
    print('n %5d p at 4,14,25'%N,*[f'{p:.7f}' for p in vals])
    if N<=10141:
        G=N*np.pi*np.ceil(float(r1)/N/np.pi)
        A=4+(G-float(r0))/float(B0)
        p=sample(N,A)
        print('   return near %.8f   p %.9f'%(A,p))
        assert p>.99996
    if N>=10144:assert max(vals)<.51
