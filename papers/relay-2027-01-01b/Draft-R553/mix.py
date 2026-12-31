"""Exact small illustrations for Joint.md. Python 3.10+, standard library only."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict

def value(n, N=None):
    return F(1) if N and n >= N and n % 2 else F(-1,3)**n

def pair(u,v,N=None):
    return sum(x*y*value((i^j).bit_count(),N) for i,x in u.items() for j,y in v.items())

def centre(m):
    return {0:F(1,3), **{1<<i:F(1,2*m) for i in range(2*m)}}

for m in [1,2,8,32]:
    z=centre(m)
    assert pair(z,z)==F(4,9*m)
    for b in range(7):
        x={(2**b-1)<<(2*m):F(1)}
        assert pair(x,z)==0
        assert pair(x,z,5)==(value(b+1,5)+F(1,3)*value(b,5))
    print("placements per orientation",m,"self",pair(z,z),"mixed residual at 4 flips",pair({15<<(2*m):1},z,5))

# Replace negative counts by a fresh single flip with 2m disjoint placements.
for m in [1,3,7]:
    for counts in product(range(-2,3),repeat=3):
        w=dict(zip([0,1,3],counts))
        u=defaultdict(F)
        neg={i:-v for i,v in w.items() if v<0}
        for i,v in w.items():
            if v>=0:
                u[i]+=F(v,3)
            else:
                for j in range(2*m):
                    u[i+(4<<j)]+=F(-v,2*m)
        assert pair(u,u)==pair(w,w)/9 + F(4,9*m)*pair(neg,neg)
print("375 exact signed replacements")

for N in [5,7,11,101]:
    w={0:3,1:1,2**N-1:-3}
    assert pair(w,w,N)==-1-6*F(1,3)**(N-1)
    assert all(value(i,N)==value(i) for i in range(N))
    assert pair(w,w)>=0
    print("first changed order",N,"negative signed score",pair(w,w,N))
for m in [1,2,3,4,5,6,8]:
    N=5
    u,v={},{}
    for i in range(2**m):
        label=sum(((1<<N)-1)<<(N*j) for j in range(m) if (i>>j)&1)
        (u if i.bit_count()%2==0 else v)[label]=F(1,2**(m-1))
    s=F(1,3)**N
    same=((1+s)/2)**m+((1-s)/2)**m
    assert pair(u,u,N)==pair(v,v,N)==same
    assert pair(u,v,N)==1
    print("order",N*m,"gain",format(float(1+1/same),".7f"))
