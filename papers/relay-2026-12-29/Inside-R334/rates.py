"""R334. Rational checks of the one-sided determinant argument."""
from fractions import Fraction as F
from math import comb


def pivots(a):
    # Schur pivots in reverse time, in exact rational arithmetic.
    for i in range(len(a)):
        pivot = a[i][i]
        yield pivot
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                a[j][k] -= a[j][i]*a[i][k]/pivot


def run(n, k, leak):
    # Pure state on a cyclic shift of n+1 coordinates. The effect tests
    # coordinate zero. Launch amplitudes are proportional to (9,4,...,leak).
    d = n+1
    x = [9,4]+[0]*(d-3)+[leak]
    beta = F(81, sum(t*t for t in x))
    q = lambda j: F(x[(-j)%d]**2,81)  # q_j / beta
    assert q(-1)>q(1)
    dot = lambda j: F(sum(x[i]*x[(i-j)%d] for i in range(d)),81)
    gram = [[int(i==j)+dot(i-j)**k for j in range(n)] for i in range(n)]
    det = F(1)
    for i, pivot in enumerate(pivots(gram)):
        cost = sum((q(j)**k for j in range(1,i+1)),F(0))
        assert pivot >= 1+1/(1+cost)
        det *= pivot
    budget = sum((q(j)**k for j in range(1,n)),F(0))
    assert budget<=2 and det>=F(4,3)**n
    # AM-GM with actual symmetric dimension, or pad the rank up to n
    # (the smaller n-by-n Gram matrix suffices for the upper check).
    rank = min(n,comb(d+k-1,k))
    assert det <= (1 + n/(rank*beta**k))**rank
    return budget


if __name__=='__main__':
    assert 33 < F(4,3)**16
    assert F(3,2)**2/F(7,8)<4
    total = 0
    for k in (1,2,3,4):
        assert 1+16*k*2**k<=33**k
        for n in range(3,17):
            for leak in (0,1,2,3):
                gap=run(n,k,leak)
                assert gap==F(leak**2,81)**k
                total+=1
    print(total,'one-sided cyclic examples checked in rational arithmetic')
    print('reverse-time pivots, determinant bounds, and constants passed')
    print('asymmetric witness with launch (9,4,...,1)')
    print('forward wrong probability',F(1,98),'backward',F(16,98))
