"""Finite R150 comparison. Python standard library, all numbers exact."""
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import product
from collections import Counter


def overlap(n, m):
    # Integer masses, divided by n*m to obtain a probability distribution.
    return {(i, j): w for i in range(n) for j in range(m)
            if (w := min((i+1)*m, (j+1)*n) - max(i*m, j*n)) > 0}


def deficient(n, m, edges):
    """A strict Hall witness, or None."""
    adj = [0]*n
    for i, j in edges:
        adj[i] |= 1 << j
    for mask in range(1, 1 << n):
        nbr = 0
        for i in range(n):
            if mask >> i & 1:
                nbr |= adj[i]
        if m*mask.bit_count() > n*nbr.bit_count():
            return mask, nbr
    return None


def balanced(n, m, edges):
    ids = list(range(n+m))
    for i, j in edges:
        a, b = ids[i], ids[n+j]
        ids = [a if k == b else k for k in ids]
    rows, cols = Counter(ids[:n]), Counter(ids[n:])
    return all(m*rows[k] == n*cols[k] for k in set(ids))


def improve(n, m, edges, witness):
    S, N = witness
    # Zero-sum perturbations with a common denominator n*m.
    row = [m*(n*((S >> i) & 1) - S.bit_count()) for i in range(n)]
    col = [n*(m*((N >> j) & 1) - N.bit_count()) for j in range(m)]
    assert sum(row) == sum(col) == 0
    assert all(col[j] > row[i] for i, j in edges)
    # Test Q = 2 and Q = 1/2. The factors below equal 1 plus the
    # perturbations rescaled by 1/(10*n*m), up to a common multiplier.
    for sign in (-1, 1):
        a = [10*n*m+sign*v for v in row]
        b = [10*n*m+sign*v for v in col]
        assert min(a+b) > 0
        for i, j in edges:
            if sign < 0:
                assert a[i] < 2*b[j] < 2*a[i]
            else:
                assert a[i] < b[j] < 2*a[i]


def support_checks():
    count = tight = exact_only = 0
    for n, m in product(range(1, 5), repeat=2):
        cells = list(product(range(n), range(m)))
        best_exact = best_tight = n*m+1
        for key in range(1 << (n*m)):
            E = [cell for k, cell in enumerate(cells) if key >> k & 1]
            count += 1
            given = deficient(n, m, E)
            good = balanced(n, m, E)
            if good:
                best_exact = min(best_exact, len(E))
            if given is None:
                assert good
                tight += 1
                best_tight = min(best_tight, len(E))
            else:
                exact_only += int(good)
                improve(n, m, E, given)
        assert best_exact == best_tight == n+m-gcd(n, m)
    print(count, 'supports on all 1..4 by 1..4 grids')
    print(tight, 'with uniform marginals and', exact_only, 'further supports with exact agreement only')
    print('All minima match n+m-gcd. Perturbations checked at Q = 2 and 1/2 on every deficient support.')


def path_checks():
    for n, m in product(range(1, 25), repeat=2):
        weights = overlap(n,m)
        assert len(weights) == n+m-gcd(n,m)
        rows, cols = Counter(), Counter()
        for (i,j), v in weights.items():
            rows[i] += v
            cols[j] += v
        assert all(rows[i]==m for i in range(n))
        assert all(cols[j]==n for j in range(m))
        x = [F((i+1)**2, n+i) for i in range(n)]
        y = [F(m+j, j+1) for j in range(m)]
        s = F(1,3)
        Q = n*sum(y)/(m*s*sum(x))
        avg = sum(v*x[i]*(y[j]/(s*x[i])) for (i,j),v in weights.items())/(m*sum(x))
        assert avg==Q
        assert max(abs(y[j]/(s*x[i])-1) for i,j in weights) >= abs(Q-1)
    print('576 overlap paths checked with nonconstant positive gains')


def example():
    L,R,c = F(-4,3),F(4,3),F(2,3)
    s,s0 = (R-c)/(c-L), -R/L
    n,m = 2,3
    r = m*s/n
    assert (R+r*L)/(1+r)==F(4,9)
    assert n*s0/(m*s)==2
    w = overlap(n,m)
    assert list(w.values())==[2,1,1,2]
    print('2 by 3 | path weights',list(w.values()),'over 6 | drift 4/9 | minimum worst error 100%')
    # The 3-cell test excludes this drift with a smaller margin.
    for k in range(1,51):
        x = [F(k), F(1)]
        h = 3*sum(x)/(2*x[0]+x[1])
        y = [h*s*x[0],h*s*x[0],h*s*x[1]]
        assert sum(y)==sum(x)
        assert h-1==F(1,2)+F(3,2*(2*k+1))
    print('50 positive three-cell trials approach 50% worst error from above')
    for d,n in ((2,10),(10,20)):
        lo=isqrt(n*n*d)
        hi=lo+1
        assert lo*lo < n*n*d < hi*hi
        if hi*s < n*s0:
            margin=n*s0/(hi*s)-1
        else:
            assert lo*s>n*s0
            margin=1-n*s0/(lo*s)
        print('r/s = sqrt(%d), n=%d | bracket %d..%d | worst error > %s'%(d,n,lo,hi,margin))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    path_checks()
    support_checks()
    example()
