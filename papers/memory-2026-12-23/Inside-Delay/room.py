"""Exact shell counts and pair transition probabilities for a finite, reused population."""
from fractions import Fraction as Q
from math import comb
from functools import lru_cache
@lru_cache(None)
def counts(n,k):
    # W_n(k) = coefficient of z^k in (1+z+z^2)^n
    if not 0<=k<=2*n:return 0
    if n==0:return int(k==0)
    return sum(counts(n-1,k-j) for j in range(3))
def shell(n,k):
    w=counts(n,k)
    x=Q(counts(n-1,k-1),w)
    d=Q(n-k,n)
    b=Q(n-1,n)*Q(counts(n-2,k-2),w)
    v=b+x/n-x*x
    r=Q(1,n)
    assert 0<=v and b<=Q(1,4)
    assert x*x-((1-x)**2-d*d)/4==r*x-3*v/4
    assert (Q(1,2)-r)*v<=2*r*b
    assert -r<=x*x-((1-x)**2-d*d)/4<=r
    if n<=64:
        # Work independently with the exact birth/death chain of type counts.
        total=0
        previous=0
        for j in range(k%2,min(k,2*n-k)+1,2):
            n2=(k-j)//2
            n0=n-j-n2
            weight=comb(n,j)*comb(n-j,n0)
            assert weight*j*(j-1)==previous
            previous=weight*n0*n2
            total+=weight
        assert previous==0 and total==w
    return x,v
def check_pools():
    # E[d] is always 9/61. Compare prepared groups with identical one-site marginals.
    mean=Q(9,61)
    for n in [61,122,244,488]:
        fixed=shell(n,n*52//61)[0]
        shared=(Q(35,61)*shell(n,0)[0]+Q(26,61)*shell(n,2*n)[0])
        # A group starts with a uniformly permuted fixed count of 0 and 2, or
        # a single common draw, or independent draws of the same 0 / 2 marginal.
        iid=sum(Q(comb(n,j)*26**j*35**(n-j),61**n)*shell(n,2*j)[0] for j in range(n+1))
        for x,v in [(fixed,Q(0)),(iid,(1-mean**2)/n),(shared,1-mean**2)]:
            error=Q(20,61)-x
            assert v/4-Q(2,n)<=error<=2*v+Q(2,n)
        assert shared==0
        print('n=%3d   fixed %.9f   iid %.9f   shared %.9f   target %.9f'%(n,fixed,iid,shared,Q(20,61)))
if __name__=='__main__':
    # Populate the coefficient table without deep recursion.
    for n in range(489):
        for k in range(2*n+1):counts(n,k)
    rows=[shell(n,k) for n in range(8,65) for k in range(2*n+1)]
    print(len(rows),'shells checked by exact integer flux and rational moments')
    check_pools()
