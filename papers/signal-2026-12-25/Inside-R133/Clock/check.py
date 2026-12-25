"""R133 clock. Exact rational checks, except the small Fourier diagnostic."""
from fractions import Fraction as Q
from itertools import product
from cmath import exp
from math import pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

def excess(values):
    return sum(w*x for w,x in zip((1,-4,6,-4,1),values))/4

def third(vals,h):
    return sum(w*x for w,x in zip((-1,3,-3,1),vals))/h**3

def J(f,s,p,m,k,b,a):
    return (m*p-k*(b-a-(1-f)/s))/s

count=0
for s,p,m,k,b,a in product(*([list(map(Q,[1,2,5]))]*6)):
    for f,g in ((Q(1,5),Q(3,5)), (Q(1),Q(0))):
        diff=J(f,s,p,m,k,b,a)-J(g,s,p,m,k,b,a)
        slope=2*k/s**2
        assert -2*diff/slope==f-g
        count+=1
print('Independent slope calibration, exact cases',count)

# K=p^2/2, pivot one, U0=x/2. q=1/2 and 3.
def clock(f,v,t):
    return t+v*t*t/2+(Q(3,2)-f)*t**3/6
def read(f,v):
    return third([clock(f,v,Q(j)) for j in range(4)],Q(1))
def source(f,x):
    return f+(1-f)*x
# Two unknown charge settings. Local phase derivative proportional to U^(-r).
for r,n in ((Q(1,2),0),(Q(1),1),(Q(1,3),-1),(Q(2,3),Q(1,2))):
    assert 2-1/r==n
    for t in range(2,9):
        # U2/U1=t^6 ensures rational powers for these exponents.
        A=Q(t)**int(6*r)
        J=Q(t)**int(6*(2*r-1))
        assert (J==1)==(r==Q(1,2)) and (J==A)==(r==1)
        assert J**r.denominator == Q(t)**(6*(2*r.numerator-r.denominator))
        assert A.numerator>1
print('Four power laws, 28 partition-response ratios. Constant response selects half in this family.')
for offset in (Q(0),Q(1,512)):
    labels=[Q(1,2)+Q(j*j,32)+offset*j**4 for j in range(-2,3)]
    assert max(labels)<=1
    for v,q in ((Q(2),Q(1,2)),(Q(3),Q(3))):
        ys=[read(f,v) for f in labels]
        assert -excess(ys)==excess(labels)==6*offset
        for j,f in enumerate(labels):
            a=Q(3,2)-f
            for t in range(8):
                x=1+v*t+a*t*t/2
                assert (v+a*t)**2/2==q+x/2+source(f,x)
                d=offset*(j-2)**4
                assert source(f-d,x)==source(f,x)+d*(x-1)
    print('Stencil, true',excess(labels),'from clock',-excess(ys),'with hidden drift',0)
assert (Q(3)**2-2**2)/(3-Q(1,2))==2
for signs in product((-1,1),repeat=5):
    assert abs(excess(list(map(Q,signs))))<=4
for signs in product((-1,1),repeat=4):
    assert abs(third(list(map(Q,signs)),Q(1)))<=8

# Rational upper bounds. 22/7 > pi. sqrt(2/3) < 41/50. sqrt(1/3) < 3/5.
W,L=2**24,2**14
P=W**4
A=Q(22,7)
sigma=Q(1,2000)
width=2*Q(41,50)*A/L + Q(3,5)*A*A/(P*L*L)+Q(L,6*W)
assert width<sigma
M=2**22
alpha=48*A/(M-1)
assert alpha<Q(36,10**6)
bias=alpha+sigma**2/2
assert bias<Q(4,10**5)
assert (sigma+alpha)**2+25*sigma**2<Q(3,1000)**2
assert 6*sigma+alpha<Q(31,10000)
assert (sigma**2/12+sigma**2/144)/(1-sigma**2/144)<Q(3,10**8)
print('Charge packet width < 0.0005, finite clock bias < 0.00004, residual RMS < 0.0031')
print('Finite clock labels',M,'maximum delay',(M-1)*Q(1,16))
for n,dev in [(2048,Q(3,1000)),(52000000,Q(503,1000))]:
    assert dev**2/(n*Q(1,5000)**2)<Q(1,8)
    print('Group size',n,'trials over 19 labels and 41 groups',n*19*41)
assert Q(19*2**41,8**21)<Q(1,100000)
assert bias+Q(1,5000)+Q(1,100000)<Q(1,4000)
assert Q(19,8400)>8*Q(1,4000)

# Floating-point diagnostic. Materialize small clock histories independently.
for M in (16,32,64,128):
    weights=[sqrt(2/(M-1))*sin(pi*j/(M-1)) for j in range(M)]
    for E in (-16.,-4.2,0.,1.,3.3,16.):
        norm=err=0.
        for k in range(-M//2,M//2):
            q=32*pi*k/M
            amp=sum(w*exp(-1j*j*(q+E)/16) for j,w in enumerate(weights))/sqrt(M)
            norm+=abs(amp)**2
            err+=abs(amp)**2*(q+E)**2
        assert abs(norm-1)<1e-12 and err<=(48*pi/(M-1))**2
print('24 small-grid Fourier diagnostics passed. No cosmological observations.')
