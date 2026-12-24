"""Finite threshold designs. Each probability decision below uses integer enclosures."""
from pathlib import Path
from math import comb
from fractions import Fraction as F
import runpy
from functools import lru_cache
floor=lru_cache(None)(runpy.run_path(str(Path(__file__).parents[1]/'Reference'/'check.py'))['two_basis_certificate'])
def cdf(n,k,p,up):
    # Directed fixed-point enclosure for (1-p)^(n-k), then exact polynomial.
    D=10**32
    def rnd(q):
        if up: return -(-q//1)
        return q//1
    x=rnd(D*(1-p))
    y=D
    m=n-k
    while m:
        if m&1:
            y=rnd(F(x*y,D))
        m//=2
        x=rnd(F(x*x,D))
    return F(y,D)*sum(comb(n,j)*p**j*(1-p)**(k-j) for j in range(k+1))

lo=F(294160911,10**12)
hi=F(294160913,10**12)
assert (1-lo)**2>F(1699,1700)>(1-hi)**2
assert floor(626)[0]>hi>lo>floor(627)[1]
print('1% recovery, 5% false acceptance, >=95% ideal retention with fresh finite references')
print('Minimum level count for mean below recovery threshold alone = 627')
ns=[10183,16125,21401,26357,31115,35737,40256,44694,49068,53387,57660,61893]
Ls=[4842,2311,1753]
def check_n(n,k):
    assert cdf(n,k,lo,True)<=F(1,20)
    assert cdf(n-1,k,hi,False)>F(1,20)
for k,n in enumerate(ns):
    check_n(n,k)
print(' k     min_n   min_L    n*L')
for k,L in enumerate(Ls):
    n=ns[k]
    assert cdf(n,k,floor(L)[1],False)>=F(19,20)
    assert cdf(n,k,floor(L-1)[0],True)<F(19,20)
    print('%2d  %8d  %6d   %d'%(k,n,L,n*L))
winner=min(n*L for n,L in zip(ns,Ls))
assert winner==ns[1]*Ls[1]
for k in range(3,11):
    n=ns[k]
    cap=winner//n
    assert cdf(n,k,floor(cap)[0],True)<F(19,20)
assert ns[11]*627>winner
print('k=3..10 fail ideal power at every equal or lower budget')
print('k>=11 require at least %d uses and 627 levels'%ns[11])
print('Minimum sum of fresh level counts:',winner)
print('Best deterministic upper-count threshold k=1. No time or energy optimum claimed.')
