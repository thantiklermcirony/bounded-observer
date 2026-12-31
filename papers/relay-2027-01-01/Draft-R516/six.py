"""Exact six-state design and five-setting counterfeit. R516."""
from fractions import Fraction as F
from itertools import combinations, product
if not __debug__:
    raise RuntimeError("Enable assertions.")
rows=[(1,0,0),(0,1,0),(0,0,1),(-12,3,4),(-3,-4,0),(3,0,-4)]
u=[tuple(F(v,d) for v in row) for row,d in zip(rows,[1,1,1,13,5,5])]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def mix(k):
    return tuple(dot(row,k) for row in zip(*u))


def rank(A):
    a=[list(row) for row in A]
    r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r]
        x=[F(v,a[r][j]) for v in a[r]]
        for t in range(r+1,len(a)):
            a[t]=[v-a[t][j]*w for v,w in zip(a[t],x)]
        r+=1
    return r


assert all(dot(x,x)==1 for x in u)
weights=[234,142,100,234,245,215]
assert sum(weights)==1170 and mix(weights)==(0,0,0)
assert mix([234,0,0,351,0,0])==mix([0,229,136,0,185,35])
q=[(x*x,y*y,z*z,2*x*y,2*x*z,2*y*z) for x,y,z in u]
assert rank(q)==6 and all(rank([q[j] for j in L])==5 for L in combinations(range(6),5))
assert rank([(1,*x) for x in u])==4
print("Center weights /1170:",weights)
print("Equal mixtures /585: [234,0,0,351,0,0] and [0,229,136,0,185,35]")
print("Quadratic rank 6. Every deletion: 5. Affine lift rank 4.")
print("Target mean sign table")
for x in u:
    print(" ".join(str((1+dot(x,y))/2).rjust(7) for y in u))


def overlap(x,y,k):
    return (1+dot(x,y)+k*(x[1]*y[2]+x[2]*y[1]))/2


def law(x,y,z,k):
    c=overlap(x,y,k)
    h=(overlap(x,z,k)+overlap(y,z,k))/2
    l=(c+2*h-1)/2
    ps=[(1+a*c+b*h+a*b*l)/4 for a,b in product((-1,1),repeat=2)]
    assert min(ps)>=0 and sum(ps)==1
    return ps


X=[u[i] for i in (0,1,2,4,5)]
for x in X:
    for sign in (-1,1):
        assert overlap(x,x,sign)==1
for x,y,z in product(X,repeat=3):
    p,q0,r=(law(x,y,z,k) for k in (-1,0,1))
    assert all(a+c==2*b for a,b,c in zip(p,q0,r))
print("Five-source rival: every outcome in 125 ordered triple tests agrees.")
def equal(k):
    g=overlap(u[1],u[2],k)
    return (1+g*g)/2
assert equal(0)==F(5,8) and (equal(1)+equal(-1))/2==F(3,4)
print("Two comparisons in a shared environment: same sign",equal(0),"versus",(equal(1)+equal(-1))/2)
print("Exact tests passed.")
