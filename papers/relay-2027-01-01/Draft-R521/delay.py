"""Exact checks for the delayed sign witness. Standard library + NumPy."""
from fractions import Fraction as F
from itertools import product, permutations
from math import prod, factorial
import numpy as np


def advance(v, s, g, skip=False):
    # Column state coordinates, chronological action. skip sums both signs.
    r = len(v)
    out = [v[0], 0]+[g*x for x in v[1:-1]]
    if skip:
        return out
    out[1] += s*g*v[0]
    out[0] += s*sum(g**(r-j)*v[j] for j in range(1,r))
    return [x/2 for x in out]


def probability(w, r, g):
    v = [F(1)]+[F(0)]*(r-1)
    for s in w:
        v = advance(v, s, g, skip=(s==0))
    return v[0]


def static(w, b2):
    # Equally weighted signs of a fixed bias, q = (1 +/- sqrt(b2))/2.
    x, y = F(1), F(0)
    for s in w:
        if s:
            x, y = (x+s*b2*y)/2, (y+s*x)/2
    return x


def test(r, g):
    b2 = g**r
    tv = F(0)
    for n in range(r+2):
        norm = F(0)
        for w in product((-1,1), repeat=n):
            value = probability(w, r, g)
            assert value > 0
            norm += value
            diff = static(w, b2) - value
            assert diff == (w[0]*w[-1]*b2/2**n if n == r+1 else 0)
            tv += abs(diff)/2
        assert norm == 1
    assert tv == b2/2
    # Tests extend to all shorter suffixes by summing letters at the end.
    for w in product((-1,1), repeat=r-1):
        assert probability(w,r,g) == probability((0,)+w,r,g)
        for s in (-1,1):
            gap = probability((s,)+w,r,g)-probability((s,0)+w,r,g)
            assert gap == s*w[-1]*b2/2**r
    # Prefixes +, +?, ... and suffixes +, ?+, ... where ? is marginalized.
    words = [()]+[(1,)+(0,)*j for j in range(r-1)]
    h = [[probability(u+v[::-1], r, g) for v in words] for u in words]
    for row in h: assert all(isinstance(x,F) for x in row)
    for j in range(r):
        t=next(t for t in range(j,r) if h[t][j])
        h[t],h[j]=h[j],h[t]
        for k in range(j+1,r):
            u=h[k][j]/h[j][j]
            h[k]=[x-u*y for x,y in zip(h[k],h[j])]
    print(f"rank {r}   g {g}   through {r} exact   TV at {r+1} = {tv}")


def qubit():
    I,X,Y,Z = np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])
    B = [I,X,Y,Z]
    kron = np.kron
    N = 27*kron(I,I)+9*(kron(X,Y)-kron(Y,Z))
    M = 9*kron(I,X)+kron(X-3*Y+9*Z,I)
    ch = [N+s*M for s in (-1,1)]  # Choi matrices times 108
    for s,C in zip((-1,1),ch):
        assert np.array_equal(C,C.conj().T)
        # Gaussian integers inside the binary64 exact range throughout.
        assert np.max(abs(C)) < 50 and factorial(4)*50**4 < 2**53
        assert (C.real%1==0).all() and (C.imag%1==0).all()
        minors=[]
        for n in range(1,5):
            d = 0
            for a in permutations(range(n)):
                inversions=sum(x>y for k,x in enumerate(a) for y in a[k+1:])
                d += (-1)**inversions * prod(C[k,j] for k,j in enumerate(a))
            assert d.imag==0 and d.real==int(d.real) and d.real>0
            minors.append(F(int(d.real),108**n))
        print("Choi leading minors",s,*minors)
        for i in range(4):
            for j in range(4):
                v = [F(int(t==i)) for t in range(4)]
                tr = np.trace(C@kron(B[i].T,B[j]))
                assert tr.imag==0 and F(int(tr.real),216)==advance(v,s,F(1,3))[j]
    total = sum(ch)
    assert np.array_equal(total.reshape(2,2,2,2).trace(axis1=1,axis2=3),108*I)
    # Exact two-hypothesis comparison after 5 calls. Positive means equal endpoints.
    corr=F(1,81)
    gap=corr/2
    print("equal endpoints:",(1+corr)/2, F(1,2), "one-block optimal success:", (1+gap)/2)
    # A fixed, preregistered midpoint classifier using independent blocks.
    from math import ceil,log
    count = ceil(2*log(20)/float(gap**2))
    print("sufficient independent five-call blocks per simple hypothesis for <= 5% error:",count)
    assert count==ceil(2*162**2*log(20))


if __name__ == "__main__":
    for r in range(2,10):
        test(r, F(1,4*r))
    test(4,F(1,3))
    qubit()
