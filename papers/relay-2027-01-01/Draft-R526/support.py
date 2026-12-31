"""Exact tables for two readers. No data needed."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from itertools import combinations

# On |00>+|11> normalized, real local projectors onto unit vectors.
# v=(P_A0 - 1/2)|psi>. All formulas below use rational arithmetic.
bases=[((1,0),(0,1)),((F(3,5),F(4,5)),(F(-4,5),F(3,5))),
       ((F(5,13),F(12,13)),(F(-12,13),F(5,13)))]
P={}; W={}
for x,y in product(range(3),repeat=2):
    for a,b in product(range(2),repeat=2):
        u,w=bases[x][a],bases[y][b]
        i=x,y,a,b
        c=u[0]*w[0]+u[1]*w[1]
        P[i]=F(1,2)*c*c
        W[i]=F(1,4)*c*(u[0]*w[0]-u[1]*w[1])
        if P[i]==0: assert W[i]==0
radius=1/(1+sum(abs(W[i])/p for i,p in P.items() if p))
for t in [-radius,0,radius]:
    Q={i:p+t*W[i] for i,p in P.items()}
    assert all(Q[i]>=0 and (Q[i]==0)==(p==0) for i,p in P.items())
    for x,y in product(range(3),repeat=2):
        assert sum(Q[x,y,a,b] for a,b in product(range(2),repeat=2))==1
        for a in range(2):
            assert sum(Q[x,y,a,b] for b in range(2))==sum(Q[x,0,a,b] for b in range(2))
            assert sum(Q[x,y,b,a] for b in range(2))==sum(Q[0,y,b,a] for b in range(2))
    target=sum(Q[0,0,0,b] for b in range(2))
    assert target==F(1,2)+t/4
    print('Same',sum(p==0 for p in P.values()),'zeros and no signalling, target',target)
print('Perturbation radius',radius)

# Balanced flags and sharp witnesses, including brute force over orderings.
def width(Fbits,m,d):
    j=0
    h=[]
    for bit in Fbits:
        j+=d*bit-m
        h.append(j)
    assert h[-1]==0
    return max(h)-min(h)
orders=cases=0
for d in range(2,42):
    for m in range(1,d):
        cases+=1
        b=[(i+1)*m//d-i*m//d for i in range(d)]
        h=[-((i+1)*m%d) for i in range(d)]
        assert all(h[i]-h[i-1]==d*b[i]-m for i in range(d))
        opt=d-gcd(d,m)
        assert width(b,m,d)==opt
        if d<=12:
            for t in combinations(range(d),m):
                assert width([int(i in t) for i in range(d)],m,d)>=opt
                orders+=1
        C=F(1,2*d)
        for sign in (-1,1):
            delta=[F(0)]*d
            delta[h.index(max(h))]=sign*C
            delta[h.index(min(h))]=-sign*C
            z=[F(0)]
            for a in delta[:-1]: z.append(z[-1]-a)
            p=[u+(1-sum(z))/d for u in z]
            q=p[1:]+p[:1]
            assert min(p)>0 and sum(p)==1
            assert [x-y for x,y in zip(p,q)]==delta
            assert sum(x*f for x,f in zip(p,b))==F(m,d)+sign*C*opt/d
print(cases,'balanced cases, both directions,',orders,'exhaustive orders')
print('17/20 coefficient',F(19,20),'required cost at 3/4',F(2,19))
