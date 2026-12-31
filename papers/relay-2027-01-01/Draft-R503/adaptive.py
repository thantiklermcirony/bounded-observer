"""Bayesian adaptive reference allocation. All table entries are exact fractions."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb
half=Q(1,2)


@lru_cache(None)
def strength(a,d):
    if d==0:
        return Q(0)
    u,v=(1+a)**d,(1-a)**d
    return (u-v)/(u+v)


def optimal(s,t):
    @lru_cache(None)
    def value(n,i,j):
        b,c=strength(s,i),strength(t,j)
        if n==0:
            return (1+b*c)/2,'stop'
        r,h=(1+s*b)/2,(1+t*c)/2
        a=r*value(n-1,i+1,j)[0]+(1-r)*value(n-1,abs(i-1),j)[0]
        z=h*value(n-1,i,j+1)[0]+(1-h)*value(n-1,i,abs(j-1))[0]
        return max(a,z),('T' if a>z else 'R' if z>a else '=')
    return value


@lru_cache(None)
def bias(n,a):
    p=(1+a)/2
    q=1-p
    return sum(comb(n,i)*abs(p**i*q**(n-i)-q**i*p**(n-i))
               for i in range(n+1))/2


def fixed(n,s,t):
    return max((1+bias(k,s)*bias(n-k,t))/2 for k in range(n+1))


def enumerate_policy(n,s,t,action):
    # Explicit latent signs and observations. No posterior recursion here.
    win=Q(0)
    mass=Q(0)
    for u,v in product([-1,1],repeat=2):
        for row in product([-1,1],repeat=n):
            p=Q(1,4)
            left,right=[],[]
            for i,y in enumerate(row):
                target=action(n-i,left,right)
                p *= (1+y*(s*u if target else t*v))/2
                (left if target else right).append(y)
            vote=sum(left)*sum(right)*u*v
            win += p*(1 if vote>0 else 0 if vote<0 else half)
            mass += p
    assert mass==1
    return win


def simple(n,left,right):
    k=len(left)+len(right)
    if k<4:
        return k<2
    a,b=sum(left[:2])==0,sum(right[:2])==0
    total=7 if a and not b else 3 if b and not a else 5
    return len(left)<total


def policy(V):
    return lambda n,a,b: V(n,abs(sum(a)),abs(sum(b)))[1]!='R'


for s,t in [(Q(3,5),Q(3,5)),(Q(1,3),Q(4,5)),(Q(1),Q(0)),(Q(1),Q(2,3))]:
    V=optimal(s,t)
    for n in range(1,9):
        assert V(n,0,0)[0]>=fixed(n,s,t)
        assert enumerate_policy(n,s,t,policy(V))==V(n,0,0)[0]
print("32 optimal policies matched complete sign and observation enumeration.")
s=t=Q(3,5)
V=optimal(s,t)
v=enumerate_policy(10,s,t,simple)
w=enumerate_policy(10,s,t,policy(V))
assert fixed(10,s,t)<v<=w==V(10,0,0)[0]
print("Ten purchases at strength 0.6. Fixed, simple adaptive and optimal adaptive")
for x in [fixed(10,s,t),v,w]:
    print(f"{str(x):25s} {float(x):.10f}")
print("Budget   best fixed    best adaptive")
for n in [2,4,6,8,10,12,16,20,30]:
    print(f"{n:6d}   {float(fixed(n,s,t)):.9f}   {float(V(n,0,0)[0]):.9f}")
