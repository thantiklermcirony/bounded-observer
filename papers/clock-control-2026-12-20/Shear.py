"""Exact split coefficients and derivative compatibility. Stdlib."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement as choose
from math import factorial


def coefficients(p,n):
    return (((1-p)*(1+p)**(2-n)+(-1)**n*(1+p)*(1-p)**(2-n))/2,
            ((1+p)**(3-n)+(-1)**n*(1-p)**(3-n))/2)


def example(p,s):
    # H(q) has entries -q1^4/(2 q0^2), q1^3/q0, 0.
    def leg(x):
        return -(1-x)*s**4/(2*(1+x)**2)-s**4/(1+x)
    return (leg(p)+leg(-p))/2


def rank(a):
    n = 0
    for j in range(len(a[0])):
        i = next((i for i in range(n,len(a)) if a[i][j]),None)
        if i is None:
            continue
        a[n],a[i] = a[i],a[n]
        for i in range(n+1,len(a)):
            if a[i][j]:
                p,q = a[n][j],a[i][j]
                a[i] = [p*x-q*y for x,y in zip(a[i],a[n])]
        n+=1
    return n


def compatibility(dim):
    # Rows are coefficients of d^5 in T(dddab;dd) for a fixed symmetric pair ab.
    # Independent blocks correspond to the total multiplicities of seven indices.
    r=0
    for indices in choose(range(dim),7):
        pairs = sorted({(i,j) for i,j in choose(range(dim),2)
                        if not (Counter((i,j))-Counter(indices))})
        block=[]
        for a,b in pairs:
            row=[]
            for i,j in pairs:
                rem = Counter(indices)
                rem.subtract([a,b,i,j])
                if min(rem.values())<0:
                    row.append(0)
                    continue
                factor = 6*(1+(i!=j))
                for n in rem.values():
                    factor //= factorial(n)
                row.append(factor)
            block.append(row)
        assert rank(block)==len(pairs)
        r+=len(pairs)
    return r


if __name__=="__main__":
    x=F(1,2)
    assert [coefficients(F(0),n) for n in [3,4,5]]==[(0,0),(1,1),(0,0)]
    assert [coefficients(x,n) for n in [3,4,5]]==[
        (-F(4,3),0),(F(28,9),F(4,3)),(-F(160,27),-F(16,9))]
    for n in range(3,6):
        a,b=coefficients(x,n)
        print(f"Order {n}: a={a}, b={b}")
    for s in [F(1,8),F(1,4),F(1,2)]:
        assert example(0*s,s)==-F(3,2)*s**4
        assert example(x,s)==-F(26,9)*s**4
        print(f"Opening {s}. Equal split {example(0*s,s)}, changed split {example(x,s)}")
    for n,m in [(2,18),(3,126),(4,560)]:
        assert compatibility(n)==m
        print(f"Dimension {n}. All {m} fifth derivative entries constrained.")
    print("No measured data.")
