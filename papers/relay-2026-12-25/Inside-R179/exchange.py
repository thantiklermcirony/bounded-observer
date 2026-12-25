"""R179. Interval bounds using rational endpoints and integer square roots."""
from fractions import Fraction as Q
from math import isqrt, prod

def roots(a):
    h=10**13
    n=isqrt(a.numerator*h*h//a.denominator)
    lo,hi=Q(n,h),Q(n+1,h)
    assert lo**2<=a<hi**2
    return lo,hi

def atan_inv(m):
    p=sum(Q((-1)**j,(2*j+1)*m**(2*j+1)) for j in range(10))
    return p,p+Q(1,21*m**21)
# Machin identity. Arctan addition, both angles in the first quadrant.
a,b=atan_inv(5)
c,d=atan_inv(239)
pi0,pi1=16*a-4*d,16*b-4*c
k0,k1=roots(Q(9,8))
assert 1600<(4*pi0/k1)**3<(4*pi1/k0)**3<1700
s=(Q(1,2),Q(1),Q(2))
A=(Q(1,16),Q(1,8),Q(1,32))
B=(A[1],A[2],A[0])
assert sorted(A)==sorted(B)
assert sorted(x*y for x,y in zip(A,s))==sorted(x*y for x,y in zip(B,s))
u0=2-Q(4,100000)
u1=2+Q(4,100000)
assert Q(1,20*1600)<2-u0 and u1**2*max(A)<4
Emax=sum(s)*k1/2
assert Emax<Q(19,10)
for label,bs,j,low,high in [('A',A,38,185965,185979),('B',B,39,190958,190973)]:
    lo=[roots(1+x*u0*u0)[0] for x in bs]
    hi=[roots(1+x*u1*u1)[1] for x in bs]
    W=prod(2*roots(x)[0]/(1+y) for x,y in zip(lo,hi))
    gap=min(q*k0/x for q,x in zip(s,hi))
    vec=[roots(v)[1]*k1*q*x/2 for v,q,x in zip(bs,s,hi)]
    MD=Q(27,512)*(sum(vec)**2+2*sum(x*x for x in vec))
    left=sum(k0*q*(1-1/x)/2 for q,x in zip(s,lo))
    right=sum(k1*q*(1-1/x)/2 for q,x in zip(s,hi))
    assert W>Q(992,1000) and MD<Q(3,100) and gap>Q(43,100)
    assert Q(low,10**6)<left<right<Q(high,10**6)
    phase0=Q(64166,100)*(Q(low,10**6)-Q(3,160000))-j*pi1
    phase1=Q(64186,100)*Q(high,10**6)-j*pi0
    assert -Q(7,100)<phase0<phase1<Q(7,100)
    print(label, "W lower, gap lower, MD upper, phase interval:",
          *(f"{float(x):.9f}" for x in (W,gap,MD,phase0,phase1)))

L=(roots(Q(8,1000))[1]+roots(Q(3,160000)/Q(43,100))[1])**2
assert L<Q(93,10000)
slow=643*Q(1,20)**2/(2*1600)
assert slow<Q(51,100000)
err0=(roots(Q(93,10000)+Q(7,100)**2/4)[1]+slow/2)**2
assert err0<Q(11,1000)
print("Static probability of wrong sign below 0.011.")

# Expansion. Use exp(-x)>=1-x and exp(x)<=1/(1-x) on 0<=x<1.
assert Q(97,100)/(1+u1**2/8)>Q(63,100)
assert Q(45,10)/Q(63,100)<8
density=((2+Q(1,32000))**2+Q(1,32000)**2)/2+Emax/1600
assert density<Q(201,100)
assert 8*pi1*Q(1,10**24)*(1+density)/3<Q(9,10**12)**2
assert Q(9,10**12)/(1-Q(25,1000))<Q(1,10**11)
assert 643*Q(1,10**11)<Q(1,10**8)
assert Emax/(1-Q(8,10**8))<2
assert 8**2*4/(1-Q(8,10**8))<17**2
egrav=roots(17*Q(1,10**11)*643**2)[1]
assert egrav<Q(84,10000)
assert (roots(Q(11,1000))[1]+Q(84,10000))**2<Q(15,1000)
print("Expanding-state error below 0.0084. Total probability of wrong sign below 0.015.")
print("PASS. Conditional arithmetic enclosures. No observational data.")
