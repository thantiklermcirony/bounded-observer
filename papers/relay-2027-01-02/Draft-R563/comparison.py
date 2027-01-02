"""Check growth versus locality, an additive cocycle, and axis sums exactly."""
from itertools import product
from fractions import Fraction
def dist(x,n):return min(x%n,(-x)%n)
for m in (2,3,7,16,64,256):
    n=2*m+1
    f=[(m*x)%n for x in range(n)]
    assert sorted(f)==list(range(n))
    assert all((-2*f[x])%n==x for x in range(n))
    for r in range(m+2):
        want=min(2*r+1,n)
        assert sum(dist(x,n)<=r for x in range(n))==want
        assert sum(dist(y,n)<=r for y in f)==want
    assert dist(f[1],n)==m
    print("cycle",n,"identical counts, one step maps to",m)
for i,j,k in product(range(17),repeat=3):
    assert ((i-j)%17+(j-k)%17)%17==(i-k)%17
print("4913 exact phase cocycles on one circle in a four-torus")
trials=0
for k in product(range(-6,7),repeat=3):
    a=sum(x*x for x in k)
    if a:
        assert sum(Fraction(x*x,a*a) for x in k)==Fraction(1,a)
        assert sum(Fraction(x*x,a*(2+3*a)) for x in k)==Fraction(1,2+3*a)
        trials+=1
print("orthogonal-axis sums",trials,"nonzero momenta")
