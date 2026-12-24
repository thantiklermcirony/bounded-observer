"""R86 flag interferometer. Rational certificate plus numerical cross-checks."""
from fractions import Fraction as Q
from math import asinh, pi, factorial, sqrt, sin, cos, atan, ceil, log
from cmath import exp

def atanbr(x):
    s=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(8))
    return s,s+x**17/17

a0,a1=atanbr(Q(1,5))
b0,b1=atanbr(Q(1,239))
p0,p1=Q(31415926,10**7),Q(31415927,10**7)
assert p0<16*a0-4*b1<16*a1-4*b0<p1
assert Q(4,16)/p0<Q(8,100)

N=20
grid=128
M=10**6
def sinhbr(z):
    assert 0<=z<5
    w=z*z
    t=z
    s=z
    for j in range(1,20):
        t=t*w/((2*j)*(2*j+1))
        s+=t
    return s,s+2*t*w/(40*41)

def mid(t):
    # The floating estimate only supplies an integer candidate.
    # Every bound on it is verified below by rational arithmetic.
    r=round(M*asinh(4*float(t))/pi)
    assert 0<r<M*8//5
    assert sinhbr(p1*Q(r-1,M))[1]<4*t<sinhbr(p0*Q(r+1,M))[0]
    # Compute e*exp(i delta) via the half-angle product P/conj(P).
    P,R=t.numerator,-t.denominator
    for n in range(N):
        d=(2*n+1)*M
        v=2*r
        P,R=P*d-R*v,R*d+P*v
        d=(n+1)*M
        P,R=P*d+R*r,R*d-P*r
    d=2*N*M
    P,R=P*d-R*r,R*d+P*r
    return Q(R*R-P*P,P*P+R*R)

def certify():
    lo=hi=Q(0)
    Y=Q(8,5)
    radius=(1+4/p0)/(2*grid)+Q(4,M)+Y/(2*N*N)+Y**3/(3*N**3)
    for e in range(-4,4):
        step=Q(2)**e/grid
        for j in range(grid):
            a,b=step*(grid+j),step*(grid+j+1)
            z=mid((a+b)/2)
            # Outward rounding avoids accumulation of large denominators.
            q=z.numerator*10**9//z.denominator
            l,h=Q(q,10**9)-radius,Q(q+1,10**9)+radius
            u,v=2*step/(1+b*b)/p1,2*step/(1+a*a)/p0
            lo+=Q((min(u*l,v*l)*10**12).__floor__(),10**12)
            hi+=Q(ceil(max(u*h,v*h)*10**12),10**12)
    return lo,hi
lo,hi=certify()
print("Rational enclosure",lo,hi,float(lo),float(hi))
assert Q(-45,100)<lo<hi<Q(-40,100)
print("PASS 1024 cells, passive magnitude below 0.08, bare triplet below -0.40")

# Verify the full flag output in the product spin basis, without using
# either formula for the inferred components of the contact.
c=exp(-1j*pi*(sqrt(17)+1)/2)
a,b=c.real,c.imag
def output(T):
    # |01>=(|S>+|T0>)/sqrt(2), |10>=(-|S>+|T0>)/sqrt(2).
    # The signal is triplet and factors out. l,m are the two z signs.
    p={(l,m):abs(l*m*T+m+l*c-1)**2/16 for l in (-1,1) for m in (-1,1)}
    assert abs(sum(p.values())-1)<1e-12
    u=sum(l*v for (l,m),v in p.items())
    w=sum(m*v for (l,m),v in p.items())
    assert abs(u-(T.real-a)/2)<1e-12
    assert abs(w-((c.conjugate()*T).real-1)/2)<1e-12
    x=2*u+a
    y=(2*w+1-a*x)/b
    assert abs(T-(x+1j*y))<1e-12
    return u,w
for j in range(500):
    output(exp(2j*pi*j/500))
print("PASS 500 independent product-basis checks of both recovered quadratures")

d=2*atan(1/16)
alpha=225/(257*pi)
eta=510/(257*pi)
assert abs(alpha-(1-sin(d))/pi)<1e-15
assert abs(eta-2*cos(d)/pi)<1e-15
cs=(2*alpha,-2*alpha,2*eta/b,-2*eta*a/b)
R=sum(abs(x) for x in cs)
assert R<2.8 and 3000*.16**2/(2*2.8**2)>log(100)
assert 12000*.16**2/(8*2.8**2)>log(100)
print(f"Flag phase a={a:.8f} b={b:.8f}, score radius R={R:.8f}")

# The independent gamma and packet checks below are numerical.
import mpmath as mp
mp.mp.dps=23
def profile(phi):
    k=4*mp.tan(phi/2)
    z=mp.asinh(k)/(1j*mp.pi)
    return complex(mp.gamma(.5+z)*mp.gamma(-z)/(mp.gamma(.5-z)*mp.gamma(z)))
def averaged(f,N):
    # Matched packet profiles, normalized separately.
    norm=[0.]*4
    sums=[0.]*4
    direct=0.
    h=(pi-2*d)/N
    for i in range(N):
        phi=d+(i+.5)*h
        T=f(phi)
        u,w=output(T)
        direct+=(-cos(phi)*T.real+sin(phi)*T.imag)*h/pi
        for j,(y,r) in enumerate(zip((u,u,w,u),
                      (max(-cos(phi),0),max(cos(phi),0),sin(phi),sin(phi)))):
            norm[j]+=r
            sums[j]+=r*y
    res=eta*b+sum(z*v/q for z,v,q in zip(cs,sums,norm))
    assert abs(direct-res)<2e-6
    return res
for g in (.01,.1,1,4,10,50,500):
    def B(phi):
        k=4*sin(phi/2)/cos(phi/2)
        return (k-1j*g)/(k+1j*g)
    assert abs(averaged(B,1600))<.08
assert abs(averaged(lambda _:1.,1600))<1e-6
W=averaged(profile,2400)
assert float(lo)<W<float(hi)
print(f"PASS three packet settings, eight passive checks, bare triplet W={W:.7f}")
