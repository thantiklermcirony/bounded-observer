"""Exact radial moment and finite error certificates. No data files needed."""
import sympy as s
from fractions import Fraction as Q
from math import isqrt
from collections import defaultdict

Z=s.Symbol('lambda', real=True)
N=s.Rational(13,2)
# L_lambda - 13/2 on a normalized x^6 exp(-x^2/2) times Laurent powers.
def apply(coeff):
    out=defaultdict(int)
    for j,v in coeff.items():
        p=6+j
        out[j-2]+=v*(Z-p*(p-1))
        out[j]+=v*(2*p+1-N)
        out[j+2]-=v
    return out
def moment(p):
    assert p%2==0 and p>=-12
    j=p//2
    return s.rf(N,j)
def squared(a):
    return s.expand(sum(x*y*moment(j+k) for j,x in a.items() for k,y in a.items()))
M=apply({0:s.S.One})
fourth=squared(apply(M))
print("norm squared of centered L f",squared(M))
print("norm squared of centered L squared f",fourth)
print("inverse fourth moment",moment(-4))
assert moment(-4)==s.Rational(4,99)
assert squared(M).subs(Z,30)==N
# Reproduce the independent older R81 moment in this basis.
assert squared(M).subs(Z,30)+240*moment(-4)==s.Rational(1069,66)
var=s.Symbol('v',real=True)
g=3*s.sqrt(2)
pairs=[(18-g,18+g),(12,30)]
# Rational upper bound for each norm. Supports a+b sqrt(2).
def between(t):
    p=s.expand(t)
    b=p.coeff(s.sqrt(2))
    a=p-b*s.sqrt(2)
    assert a.is_Rational and b.is_Rational
    a,b=Q(a),Q(b)
    k=10**18
    lo=isqrt(2*k*k)
    return sorted([a+b*Q(lo,k),a+b*Q(lo+1,k)])
def root(q):
    k=10**16
    lo=isqrt(q.numerator*k*k//q.denominator)
    assert Q(lo*lo,k*k)<=q<Q((lo+1)**2,k*k)
    return Q(lo,k),Q(lo+1,k)
def bound(pair,u,div):
    a,b=pair
    lead2=Q(s.expand((b-a)**2*moment(-4)))*u*u/(4*div*div)
    l,r=root(lead2)
    remain=sum(root(between(fourth.subs(Z,v))[1])[1] for v in pair)*u*u/(8*div)
    return max(0,l-remain)**2,(r+remain)**2
def limits(u):
    p=bound(pairs[0],u,2)
    w=bound(pairs[1],u,1)
    return [p,w,(p[0]+w[0]/3,p[1]+w[1]/3),(-p[1]/4+w[0]/18,-p[0]/4+w[1]/18)]
def outward(lo,hi):
    k=10**13
    return (lo*k//1,-((-hi*k)//1))
print("T, read time, intervals in units of 10^-13 for miss, W, D and H-1/4")
for T in [128,1024,4096]:
    for t,u in [(T,Q(2,T)),(2*T,Q(3,2*T)),("late",Q(1,T))]:
        info=limits(u)
        print(T,t,*(outward(*v) for v in info))
        assert info[0][0]>0 and info[-1][0]>0
        if T>=1024:
            assert info[0][1]<Q(1,10**6)
            assert info[2][1]<Q(1,10**5)
print("late energy-size coefficients, ideal and certified",Q(9,16),Q(9,4),Q(126,8))
print("leading W / miss",s.simplify((30-12)**2/(g*g)))
# The signal-dependent radial splitting follows from exact first moments.
for lam in (18-g,18+g):
    print("branch",lam,"radius squared at t=0",s.expand(N+(lam-30)*moment(-2)))
