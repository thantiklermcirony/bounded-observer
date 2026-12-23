"""Exact rational tests and floating-point diagnostics for phase comparisons."""
from fractions import Fraction as F
from math import tanh,cosh,tan,cos,sin,sqrt,pi
from random import Random
rng=Random(62271)
def ratio(x,y,z):return (x+y)*(y+z)/(x*z)
def inc(y):return [b-a for a,b in zip(y,y[1:])]
def triples(a):return [ratio(*a[i:i+3]) for i in range(len(a)-2)]
for j in range(96):
    r=F(31+j,30)
    c=F(rng.randint(1,30),20)
    u=[r**n for n in range(13)]
    v=[(2*x+c)/(x+c) for x in u]
    I=inc(v)
    R=(1+r)**2/r
    assert all(x>0 for x in I)
    assert triples(I)==[R]*10
    assert triples(inc(v[::2]))==[(R-2)**2]*4
    assert triples([F(19,7)*x for x in I])==triples(I)
    for i in range(10):
        x,y,z=I[i:i+3]
        assert z==y*(x+y)/((R-1)*x-y)
print('96 rational fractional linear chains. Gain, unique forecast and doubled spacing passed.')
# Five-point interpolation of a homogeneous determinant defect.
def ev(z,perturb):
    # Four invertible maps with arbitrary common projective denominator convention.
    q=[(2*3**j*z+4,3**j*z+6) for j in range(4)]
    if perturb:q[2]=(q[2][0]+z,q[2][1])
    def det(i,j):return q[i][0]*q[j][1]-q[i][1]*q[j][0]
    return det(0,2)*det(1,3)-F(16,3)*det(0,1)*det(2,3)
def extrap(f,z):
    u=[F(2)**i for i in range(5)]
    total=0
    for t in u:
        term=f(t)
        for a in u:
            if t!=a:term*= (z-a)/(t-a)
        total+=term
    return total
for test in [False,True]:
    for j in range(-10,16):
        z=F(2)**j
        assert extrap(lambda x:ev(x,test),z)==ev(z,test)
        if not test:assert not ev(z,test)
assert ev(F(1),True)!=0
print('Two determinant polynomials, 52 rational continuation tests.')
for j in (3,4,5,7):
    h=2.**-j
    eta=h*h/32
    for K,fn,C in [(-1,tanh,cosh(h)),(0,lambda s:s,1.),(1,tan,cos(h))]:
        I=inc([fn((i-4.5)*h) for i in range(10)])
        assert max(abs(sqrt(x)/2-C) for x in triples(I))<3e-15
        assert all(1/8<=x/(4*h)<=1/2 for x in I)
        lo,hi=C*(1-eta)/(1+eta),C*(1+eta)/(1-eta)
        if K==-1:assert lo>1+h*h/4
        if K==1:assert hi<1-h*h/4
        if K==0:assert lo>1-h*h/4 and hi<1+h*h/4
print('12 nine-bin phase settings and uncertainty margins passed.')
h=.125
rho=.08
k=sqrt(2)*h
for n in (1,2,5,12,70):
    w=2*pi*n/h
    def primitive(s):return tanh(s)-rho*sin(w*s)/w
    def R(s,step):return ratio(*inc([primitive(s+i*step) for i in range(4)]))
    centers=[rng.uniform(-1,.45) for i in range(1001)]
    exact=max(abs(R(s,h)-4*cosh(h)**2) for s in centers)
    extra=max(abs(R(s,k)-4*cosh(k)**2) for s in centers)
    origin=(-2+rho*w*w)/(2*(1-rho))
    assert exact<1e-12 and origin>0 and extra>1.e-8
    print('%d cycles. K(0)=%+.6g, spacing h matches, second-spacing max sampled residual %.6g'%(n,origin,extra))
print('Synthetic tests only. Exact stationarity at every center is a theorem assumption.')
