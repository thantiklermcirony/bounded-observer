"""Exact layout counts for the unwrapped R249 construction."""
from math import comb
from fractions import Fraction as F

def sites(n,r,s,M):
    # Open storage arms, all width introduced in source, no cropping in flight.
    W=2*r+1
    assert M>=n+r+s+1 and 2*s+1<=W+n
    # Omit all unneeded positions. Newly escaped branches march onward.
    prep=(r+1)**2
    fast=sum(W+i for i in range(1,n+1))+(M-r-n)*(W+n)
    slow=sum((W+i)*(M-r-i+1) for i in range(1,n+1))
    return prep,fast,slow
for n,r,full,short in [(2,1,264,124),(4,2,1279,577),(6,3,3550,1574)]:
    L=n+2*r+1
    assert sum(sites(n,r,r,4*L))==full
    assert sum(sites(n,r,r,2*L))==short
print('flight   width  write  last  prep   fast rails   slow rails    total positions')
for n,r in [(64,50),(256,160),(4096,512)]:
    L=n+2*r+1
    for m in [4*L,2*L]:
        a,b,c=sites(n,r,r,m)
        print(f"{n:6d} {2*r+1:6d} {L:6d} {m:6d} {a:7d} {b:11d} {c:12d} {a+b+c:14d}")
# Exact bound for the reset clock over its full guaranteed window.
L=577
m=2*L
blank=F(sum(comb(m,k)*3**k for k in range(L)),4**m)
assert 0<blank<F(1,10**70)
print("Reset clock L=577. Uniform blank probability of the clock alone below 1e-70.")
